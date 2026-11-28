"""Checks on the built site. Run `sh tools/build.sh` first."""
import html
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
SITE_URL = "https://rayofsunshine98.github.io"

MENU = ["/research/", "/experience/", "/publications/", "/talks/", "/awards/",
        "/journey/", "/hobbies/"]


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


if __name__ == "__main__":
    unittest.main()
