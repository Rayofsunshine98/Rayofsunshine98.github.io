"""Checks on the built site. Run `sh tools/build.sh` first."""
import html
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
SITE_URL = "https://rayofsunshine98.github.io"

MENU = ["/research/", "/experience/", "/publications/", "/talks/", "/awards/",
        "/journey/", "/hobbies/"]
PAGES = ["/"] + MENU

# Old blocks that may be missing from the new site, keyed by a normalized
# substring of the old block.
ALLOWED_CHANGES = {
    "iamacodingemthusiast": "typos fixed: 'emthusiast', 'meet'",
    "draftsummary": "visible draft note removed",
    "journalmanuscriptinpreparation": "LSTM paper is now published",
    "configurationoverarchitecturedeeplearningmodels": "LSTM entry: published, new title",
    "6publications": "statistics strip dropped",
    "6conferencetalks": "statistics strip dropped",
    "5yearsinpractice": "statistics strip dropped",
    "3countriesworked": "statistics strip dropped",
    "edmontonalbertacanada": "location is shown in the sidebar",
    "professionalpractice": "replaced by the Work heading",
    "conferencepapers": "replaced by the Publications page title",
    "selectedpresentations": "replaced by the Talks page title",
    "awardsservice": "split into Awards and Volunteer",
}


def page(url):
    """HTML of the built page served at `url`."""
    return (SITE / url.strip("/") / "index.html").read_text(encoding="utf-8")


def norm(s):
    """Unescape entities, lowercase and keep only alphanumerics."""
    return "".join(c for c in html.unescape(s).lower() if c.isalnum())


class _Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self._hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._hidden += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._hidden -= 1

    def handle_data(self, data):
        if not self._hidden:
            self.parts.append(data)


def text(url):
    """Normalized visible text of the page at `url`."""
    parser = _Text()
    parser.feed(page(url))
    return norm("".join(parser.parts))


class Scaffold(unittest.TestCase):
    def test_sidebar_and_menu(self):
        body = page("/")
        for url in MENU:
            self.assertIn(f'href="{SITE_URL}{url}"', body)
        for s in ["Raymond Xu", "mailto:raymond.xu@ualberta.ca",
                  "https://www.linkedin.com/in/raymond-x-30591a17b",
                  "https://github.com/Rayofsunshine98", "/assets/Raymond_Xu_CV.pdf"]:
            self.assertIn(s, body)
        self.assertTrue((SITE / "assets/Raymond_Xu_CV.pdf").is_file())

    def test_repo_files_not_published(self):
        self.assertTrue((SITE / "index.html").is_file(), "site not built")
        for p in ["profile", "docs", "tests", "tools", "README.md", "README.html",
                  "LICENSE", "LICENSE-academicpages", "Gemfile"]:
            self.assertFalse((SITE / p).exists(), p)

    def test_no_template_or_third_party_leftovers(self):
        home = page("/").lower()
        for f in SITE.rglob("*"):
            if f.suffix in {".html", ".xml", ".json", ".css", ".js"}:
                body = f.read_text(errors="ignore").lower()
                for bad in ["shelmanov", "iinemo", "mbzuai"]:
                    self.assertNotIn(bad, body, f"{bad} in {f}")
        self.assertNotIn("mathjax", home)
        self.assertNotIn("feed.xml", home)


class _OldBlocks(HTMLParser):
    """Text of each content block inside <main> of the old page."""

    def __init__(self):
        super().__init__()
        self.stack = []  # [tag, wanted, parts, has_h4]
        self.blocks = []
        self.in_main = False

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main = True
        if not self.in_main or tag not in ("h3", "h4", "li", "p", "span"):
            return
        classes = (dict(attrs).get("class") or "").split()
        if tag == "span":
            wanted = bool({"card-tag", "tl-when"} & set(classes))
        else:
            wanted = "kicker" not in classes
        if tag == "h4":
            for entry in self.stack:
                entry[3] = True
        self.stack.append([tag, wanted, [], False])

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if not self.in_main or not self.stack or self.stack[-1][0] != tag:
            return
        name, wanted, parts, has_h4 = self.stack.pop()
        if wanted and not (name == "li" and has_h4):
            self.blocks.append("".join(parts))

    def handle_data(self, data):
        for entry in self.stack:
            entry[2].append(data)


class Content(unittest.TestCase):
    def test_old_content_carried_over(self):
        old = subprocess.check_output(
            ["git", "show", "25ab75e:index.html"], cwd=ROOT, text=True)
        parser = _OldBlocks()
        parser.feed(old)
        self.assertGreater(len(parser.blocks), 150, "old page not parsed")
        site = "".join(text(u) for u in PAGES)
        missing = [
            " ".join(b.split()) for b in parser.blocks
            if norm(b) not in site
            and not any(key in norm(b) for key in ALLOWED_CHANGES)
        ]
        self.assertEqual(missing, [])

    def test_content_on_the_right_page(self):
        for url, s in [("/", "M.Eng. Civil Engineering"), ("/research/", "Beaver dam"),
                       ("/experience/", "BGC Engineering"), ("/experience/", "VP Communications"),
                       ("/publications/", "Critical State Line"), ("/talks/", "Upperbound 2024"),
                       ("/awards/", "Falling Walls Lab")]:
            self.assertIn(norm(s), text(url), f"{s} on {url}")

    def test_lstm_published_and_typos_fixed(self):
        for url in ["/research/", "/publications/"]:
            self.assertIn("researchgate.net/publication/417857049", page(url))
            self.assertIn(norm("Published"), text(url))
        everything = "".join(text(u) for u in PAGES)
        for bad in ["emthusiast", "manuscript in preparation", "Manuscript in review",
                    "Draft summary", "Snowmelt-Dominated Headwater Watersheds of"]:
            self.assertNotIn(norm(bad), everything)


class Banner(unittest.TestCase):
    def test_banner_on_every_page(self):
        for url in PAGES:
            body = page(url)
            self.assertEqual(body.count('class="site-banner"'), 1, url)
            self.assertLess(body.index('class="masthead"'),
                            body.index('class="site-banner"'), url)
        self.assertTrue((SITE / "images/banner.jpg").is_file())


class _Refs(HTMLParser):
    """Every href and src on a page, and every image source."""

    def __init__(self):
        super().__init__()
        self.refs = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.refs += [attrs[k] for k in ("href", "src") if attrs.get(k)]
        if tag == "img":
            self.images.append(attrs.get("src") or "")


def refs(url):
    parser = _Refs()
    parser.feed(page(url))
    return parser


class Galleries(unittest.TestCase):
    def test_galleries(self):
        for url, folder, count in [("/journey/", "journey", 4), ("/hobbies/", "hobbies", 6)]:
            found = [s for s in refs(url).images if f"/images/{folder}/" in s]
            self.assertEqual(len(found), count, url)
        self.assertIn(norm("My Academic Journey"), text("/journey/"))

    def test_internal_links_and_images_resolve(self):
        broken = []
        for url in PAGES:
            for ref in refs(url).refs:
                if ref.startswith(SITE_URL):
                    ref = ref[len(SITE_URL):] or "/"
                if not ref.startswith("/") or ref.startswith("//"):
                    continue
                target = SITE / unquote(urlsplit(ref).path).lstrip("/")
                if target.is_dir():
                    target = target / "index.html"
                if not target.is_file():
                    broken.append((url, ref))
        self.assertEqual(broken, [])


class Checkout(unittest.TestCase):
    def test_no_site_source_is_git_ignored(self):
        """GitHub builds only committed files, so no source may be ignored."""
        ignored = subprocess.check_output(
            ["git", "ls-files", "--others", "--ignored", "--exclude-standard", "--",
             "_data", "_includes", "_layouts", "_pages", "_sass", "assets", "images",
             "tests", "tools"], cwd=ROOT, text=True).splitlines()
        junk = (".DS_Store", ".pyc")
        self.assertEqual([f for f in ignored if not f.endswith(junk)], [])


if __name__ == "__main__":
    unittest.main()
