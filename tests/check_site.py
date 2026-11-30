"""Checks on the built site. Run `sh tools/build.sh` first."""
import html
import re
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
SITE_URL = "https://rayofsunshine98.github.io"

MENU = ["/research/", "/experience/", "/publications/", "/talks/", "/awards/",
        "/photos/"]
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


def content(url):
    """HTML of the page's own content, without menu and sidebar."""
    body = page(url).split('class="page__content"', 1)[1]
    return body.split("</section>", 1)[0]


class Resume(unittest.TestCase):
    def test_publications_split_into_journal_and_conference(self):
        body = content("/publications/")
        self.assertIn('id="journal-articles"', body)
        self.assertIn('id="conference-papers"', body)
        journal, conference = body.split('id="journal-articles"')[1].split(
            'id="conference-papers"')
        for part, titles in [
                (journal, ["Configuration over Architecture", "SLIDE-H",
                           "Automated Digital Twin Framework"]),
                (conference, ["Calibrating Rock Scour Rate Parameters",
                              "A Progress Update", "Critical State Line",
                              "Scaled-Down Simulation",
                              "Short-Term Streamflow Forecasts"])]:
            self.assertEqual(part.count("<li>"), len(titles))
            for title in titles:
                self.assertIn(norm(title), norm(part))

    def test_research_projects_match_resume(self):
        found = [norm(h) for h in re.findall(r"<h2[^>]*>(.*?)</h2>", content("/research/"))]
        self.assertEqual(found, [norm(h) for h in [
            "SLIDE: Automated InSAR Screening for Slow-moving Landslide Detection",
            "Automated Beaver Pond Identification along Railway Corridors",
            "Bayesian Inference for Rock Scour Parameter Calibration with Machine Learning",
            "Systematic Evaluation of LSTM Models for Daily Streamflow Forecasting",
            "Machine Learning Prediction of Wildfire Occurrence in Alberta"]])

    def test_awards_match_ccv_newest_first(self):
        body = content("/awards/")
        self.assertEqual(body.count("<li>"), 12)
        expected = ["Graduate Student Design Competition Champion", "GeoPardy Champion",
                    "Falling Walls Lab Edmonton 2026 Finalist", "AI for Earth Program Scholarship",
                    "Graduate Entrance Scholarship", "with Distinction",
                    "Civil Geotechnical Capstone Design", "Research Award",
                    "Karel Puffer Civil Engineering Award",
                    "University of Alberta Undergraduate Scholarship",
                    "Undergraduate Academic Excellence Award", "First-Class Standing"]
        items = [norm(i) for i in re.findall(r"<li>(.*?)</li>", body, re.S)]
        for name, item in zip(expected, items):
            self.assertIn(norm(name), item)
        self.assertNotIn("$", body)

    def test_talks_match_resume(self):
        body = content("/talks/")
        self.assertEqual(body.count("<li>"), 8)
        for s in ["79th Canadian Geotechnical Society Conference",
                  "Geotechnical Connection Conference", "Thomson East-coast Line",
                  "Penticton", "Upperbound 2024", "Robotics &amp; Intelligent Systems Expo",
                  "Winter Regime", "Ice-breakup Timing"]:
            self.assertIn(norm(s), norm(body), s)


class Sidebar(unittest.TestCase):
    def test_links_are_named_icons_without_text(self):
        body = page("/").split('class="author__urls ', 1)[1].split("</ul>", 1)[0]
        links = re.findall(r"<a ([^>]*)>(.*?)</a>", body, re.S)
        names = []
        for attrs, inner in links:
            self.assertEqual(re.sub(r"<[^>]+>", "", inner).strip(), "")
            label = re.search(r'aria-label="([^"]+)"', attrs)
            names.append(label.group(1) if label else None)
        self.assertEqual(names, ["Email", "CV", "ResearchGate", "GitHub", "LinkedIn"])

    def test_cv_and_researchgate_icons(self):
        body = page("/").split('class="author__urls ', 1)[1].split("</ul>", 1)[0]
        links = {label: (href, inner) for href, label, inner in re.findall(
            r'<a href="([^"]*)" aria-label="([^"]+)"[^>]*>(.*?)</a>', body, re.S)}
        self.assertIn("ai-cv ", links["CV"][1])
        self.assertIn("fa-researchgate", links["ResearchGate"][1])
        self.assertEqual(links["ResearchGate"][0],
                         "https://www.researchgate.net/profile/Raymond_Xu9")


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
        self.assertIn('<h1 class="page__title" itemprop="headline">Photos</h1>', page("/photos/"))
        self.assertIn(f'<a href="{SITE_URL}/photos/">Photos</a>', page("/"))
        self.assertFalse((SITE / "journey").exists())

    def test_photos_page_lists_every_photo_in_the_folder(self):
        data = (ROOT / "_data/photos.yml").read_text(encoding="utf-8")
        listed = re.findall(r"^- file: (\S+)", data, re.M)
        on_disk = sorted(p.name for p in (ROOT / "images/photos").glob("*.jpg"))
        self.assertEqual(sorted(listed), on_disk)
        shown = [s.rsplit("/", 1)[1] for s in refs("/photos/").images
                 if "/images/photos/" in s]
        self.assertEqual(shown, listed)
        self.assertEqual(len(re.findall(r"^  description:", data, re.M)), len(listed))

    def test_empty_photo_fields_leave_no_stray_marks(self):
        body = page("/photos/")
        self.assertNotIn("<strong></strong>", body)
        self.assertNotIn('<span class="photo-description"></span>', body)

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


class Pictures(unittest.TestCase):
    def test_tab_icon_and_profile_picture_are_separate_files(self):
        body = page("/")
        self.assertIn(f'<link rel="icon" href="{SITE_URL}/images/avatar.png">', body)
        found = refs("/").images
        self.assertIn(f"{SITE_URL}/images/profile.jpg", found)
        self.assertNotIn(f"{SITE_URL}/images/avatar.png", found)


class Privacy(unittest.TestCase):
    def test_photos_carry_no_metadata(self):
        """Phone photos record where they were taken; none of that is published."""
        tagged = []
        for p in sorted((ROOT / "images").rglob("*")):
            if p.suffix.lower() in {".jpg", ".jpeg", ".png"}:
                with Image.open(p) as image:
                    if image.getexif():
                        tagged.append(p.name)
        self.assertEqual(tagged, [])


class Markup(unittest.TestCase):
    def test_no_list_or_heading_marks_shown_as_text(self):
        for url in PAGES:
            for block in re.findall(r"<p>(.*?)</p>", content(url), re.S):
                self.assertNotRegex(block, r"(^|\n)\s*(#{2,}|-(?=\w))", url)

    def test_about_and_experience_lists(self):
        def items(kind, url):
            return [b.count("<li>") for b in
                    re.findall(rf"<{kind}>(.*?)</{kind}>", content(url), re.S)]

        self.assertEqual(items("ol", "/"), [2])
        self.assertEqual(items("ul", "/experience/"), [2, 4, 2, 2, 1])
        self.assertEqual(len(re.findall(r"<h3[ >]", content("/experience/"))), 8)


class Removed(unittest.TestCase):
    def test_hobbies_page_is_gone(self):
        self.assertFalse((SITE / "hobbies").exists())
        self.assertFalse((SITE / "images/hobbies").exists())
        for url in PAGES:
            self.assertNotIn("/hobbies/", page(url), url)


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
