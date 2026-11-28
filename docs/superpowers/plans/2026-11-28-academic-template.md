# Academic Pages Template Migration Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the single-page portfolio with an Academic Pages (Jekyll) site: top menu, banner photo, profile sidebar and eight pages.

**Architecture:** Copy only the theme files from the template into this repo; all content is new Markdown in `_pages/` and photo lists in `_data/`. The site is built locally in Docker with the same `github-pages` gem GitHub uses, and a stdlib Python test checks the built `_site/`.

**Tech Stack:** Jekyll via `github-pages`, Liquid, SCSS, Docker (`ruby:3.2`), Python 3 `unittest`, Pillow.

**Spec:** `docs/superpowers/specs/2026-11-28-academic-template-design.md`

## Global Constraints

- All paths are relative to `/Users/ukdr-kallang/Github/intro/Rayofsunshine98.github.io`. Run commands there.
- Work and commit on local branch `academic-template`. **Do not push or merge into `main`** without Raymond's go-ahead.
- End commit messages with `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`.
- Template source: `https://github.com/IINemo/iinemo.github.io`, commit `ece19732960e8d39b20acd943d3f480347771f5b`, cloned into a new empty scratch directory outside the repo. Copy files; run nothing from the clone.
- None of the template owner's text, photos, links or sample content may appear.
- Old content source of truth: `git show 25ab75e:index.html`. Copy wording as is, except the changes in `ALLOWED_CHANGES` (Task 2).
- Only GitHub Pages supported plugins. `.nojekyll` is removed.
- Excluded from the build: `profile/`, `docs/`, `tests/`, `tools/`, `README.md`, `LICENSE`, `LICENSE-academicpages`, `Gemfile`, `Gemfile.lock`, `vendor/`.
- `LICENSE` is unchanged; the template's MIT notice is `LICENSE-academicpages`.
- CV stays at `assets/Raymond_Xu_CV.pdf`.
- LinkedIn: `https://www.linkedin.com/in/raymond-x-30591a17b`.
- LSTM paper: status "Published", title "Configuration over Architecture: Deep Learning Models for Daily Streamflow Forecasting in Snowmelt-Dominated Watersheds of Southwestern Alberta", link `https://www.researchgate.net/publication/417857049_Configuration_over_Architecture_Deep_Learning_Models_for_Daily_Streamflow_Forecasting_in_Snowmelt-Dominated_Watersheds_of_Southwestern_Alberta`, existing authors and year, no venue.

## Review Focus

1. Desktop scrolling with a banner: the template sidebar is `position: fixed`, so it can cover the banner or footer. It should scroll past the banner, then stay below the menu without covering anything. (Task 3)
2. Phone width (390 px): menu collapses to a button, banner is shorter, sidebar stacks above content, no sideways scrolling. (Tasks 3, 5)
3. A real phone photo (rotated by EXIF, GPS tagged, very large): should come out upright, metadata-free and at most 1600 px. (Task 4)
4. An empty photo list or a hobby with no photos: the page still builds with no broken image. (Task 4)
5. Repo-only files published by GitHub's Markdown handling: `profile/`, `docs/` and `README.md` must not become site pages. (Task 1)

## File Map

| Path | Responsibility |
|---|---|
| `_config.yml`, `_data/navigation.yml` | Site identity, sidebar fields, menu |
| `_includes/`, `_layouts/`, `_sass/`, `assets/{css,js,fonts,webfonts}` | Theme, copied from template |
| `_sass/_custom.scss` | Our only style overrides: banner, sidebar, photo grid |
| `_includes/banner.html`, `_includes/photo-grid.html` | Banner; reusable photo grid |
| `_pages/*.md` | Page content |
| `_data/journey.yml`, `_data/hobbies.yml` | Photo lists |
| `images/` | Avatar, banner, gallery placeholders |
| `Gemfile`, `tools/build.sh`, `tools/preview.sh` | Docker build and preview |
| `tools/prepare_photo.py` | Resize and strip metadata |
| `tests/check_site.py`, `tests/test_prepare_photo.py` | Checks |

---

### Task 1: Scaffold the theme and build it

**Files:**
- Create: `.gitignore`, `Gemfile`, `tools/build.sh`, `tools/preview.sh`, `_config.preview.yml`, `_config.yml`, `_data/navigation.yml`, `_pages/about.md`, `_pages/404.md`, `images/avatar.png`, `LICENSE-academicpages`, `tests/check_site.py`
- Copy from template: `_includes/`, `_layouts/`, `_sass/`, `_data/ui-text.yml`, `assets/css/{main.scss,academicons.css}`, `assets/js/main.min.js`, `assets/fonts/`, `assets/webfonts/`, `LICENSE` → `LICENSE-academicpages`
- Modify: `_includes/author-profile.html`, `_includes/head.html`, `_includes/head/custom.html`, `_includes/footer/custom.html`
- Delete: `index.html`, `styles.css`, `script.js`, `.nojekyll`, `.githubignore`

**Interfaces:**
- Produces: `sh tools/build.sh` writes `_site/`; `sh tools/preview.sh` serves `http://localhost:4000`; in `tests/check_site.py`: `SITE: Path`, `page(url: str) -> str` (HTML of `_site/<url>/index.html`), `norm(s: str) -> str` (unescape entities, lowercase, keep only alphanumerics), `text(url: str) -> str` (normalized visible text of a page); author field `cv`.

- [ ] **Step 1: Create the branch and commit the spec and plan**

```bash
git switch -c academic-template && git add docs && git commit -m "docs: add template migration design and plan"
```

- [ ] **Step 2: Write `tests/check_site.py` with these tests (`unittest`)**

```python
MENU = ["/research/", "/experience/", "/publications/", "/talks/", "/awards/", "/journey/", "/hobbies/"]

class Scaffold(unittest.TestCase):
    def test_sidebar_and_menu(self):
        html = page("/")
        for url in MENU:
            self.assertIn(f'href="https://rayofsunshine98.github.io{url}"', html)
        for s in ["Raymond Xu", "mailto:raymond.xu@ualberta.ca",
                  "https://www.linkedin.com/in/raymond-x-30591a17b",
                  "https://github.com/Rayofsunshine98", "/assets/Raymond_Xu_CV.pdf"]:
            self.assertIn(s, html)
        self.assertTrue((SITE / "assets/Raymond_Xu_CV.pdf").is_file())

    def test_repo_files_not_published(self):
        for p in ["profile", "docs", "tests", "tools", "README.md", "README.html",
                  "LICENSE", "LICENSE-academicpages", "Gemfile"]:
            self.assertFalse((SITE / p).exists(), p)

    def test_no_template_or_third_party_leftovers(self):
        for f in SITE.rglob("*"):
            if f.suffix in {".html", ".xml", ".json", ".css", ".js"}:
                body = f.read_text(errors="ignore").lower()
                for bad in ["shelmanov", "iinemo", "mbzuai"]:
                    self.assertNotIn(bad, body, f"{bad} in {f}")
        self.assertNotIn("mathjax", page("/").lower())
        self.assertNotIn("feed.xml", page("/"))
```

- [ ] **Step 3: Run `python3 tests/check_site.py`.** Expected: errors, `_site/index.html` not found.

- [ ] **Step 4: Copy the theme files and make the deletions listed above.** `git rm --cached .DS_Store`. `.gitignore` lines: `.DS_Store`, `_site/`, `.jekyll-cache/`, `.sass-cache/`, `.jekyll-metadata`, `Gemfile.lock`, `vendor/`, `.bundle/`, `__pycache__/`.

- [ ] **Step 5: Write the build files**

`Gemfile`: source rubygems; `gem "github-pages", group: :jekyll_plugins`; `gem "webrick", "~> 1.8"`.
`_config.preview.yml`: `url: "http://localhost:4000"`.
`tools/build.sh` (`set -e`, run from repo root):

```sh
docker run --rm -v "$PWD":/site -v rx-site-bundle:/usr/local/bundle -w /site \
  -e JEKYLL_ENV=production ruby:3.2 sh -c "bundle install --quiet && bundle exec jekyll build --trace"
```

`tools/preview.sh`: same image and volumes plus `-p 127.0.0.1:4000:4000`, command `jekyll serve --host 0.0.0.0 --config _config.yml,_config.preview.yml`. It overwrites `_site/` with localhost links, so rebuild before testing.

- [ ] **Step 6: Write `_config.yml`**

`locale: en-US`; `title` and `name`: `Raymond Xu`; `title_separator: "-"`; `description`: "Machine learning for geohazards, remote sensing, and water resources"; `url: https://rayofsunshine98.github.io`; `baseurl: ""`; `repository: Rayofsunshine98/Rayofsunshine98.github.io`.
`author`: `avatar: avatar.png`, `name: Raymond Xu`, `bio: "M.Sc. Researcher, University of Alberta"`, `location: Edmonton`, `email: raymond.xu@ualberta.ca`, `github: Rayofsunshine98`, `linkedin: raymond-x-30591a17b`, `cv: /assets/Raymond_Xu_CV.pdf`.
`include: [_pages]`; `exclude`: the Global Constraints list; `plugins: [jekyll-sitemap]`; `atom_feed: {hide: true}`; `analytics: {provider: false}`; `comments: {provider: false}`; defaults for type `pages`: `layout: single`, `author_profile: true`.
Take the `markdown`, `kramdown`, `sass`, `compress_html`, `permalink`, `timezone` and `future` settings from the template's `_config.yml` unchanged.

`_data/navigation.yml` `main:` titles in order, with the `MENU` URLs: Research Projects, Experience, Publications, Talks, Awards, Journey, Hobbies.

- [ ] **Step 7: Edit the includes**
  - `author-profile.html`: after the email item, add an `author.cv` item (`{{ base_path }}{{ author.cv }}`, icon `fas fa-fw fa-file-pdf`, label `CV`).
  - `head.html`: delete the feed `<link>`.
  - `head/custom.html`: keep only the `base_path` include, the "RX" SVG data-URI icon from the old `index.html`, `theme-color`, and the `academicons.css` link.
  - `footer/custom.html`: empty apart from its comments.

- [ ] **Step 8: Add stubs.** `images/avatar.png` is a generated 400×400 square, `#1f6f8b`, white "RX" (Pillow, one-off script in scratchpad). `_pages/about.md`: `permalink: /`, `title: "Raymond Xu"`. `_pages/404.md`: `permalink: /404.html`, "Page not found" and a home link.

- [ ] **Step 9: Run `sh tools/build.sh && python3 tests/check_site.py`.** Expected: build ends with `done in`, 3 tests OK. First run downloads the image and gems.

- [ ] **Step 10: Commit** with message `feat: scaffold Academic Pages theme`. Check `git status` first: no `_site/` or `.DS_Store` additions.

---

### Task 2: Move the content onto its pages

**Files:**
- Modify: `_pages/about.md`, `tests/check_site.py`
- Create: `_pages/research.md`, `experience.md`, `publications.md`, `talks.md`, `awards.md` (all in `_pages/`)

**Interfaces:**
- Consumes: `page`, `text`, `norm` from Task 1.
- Produces: pages at the first five `MENU` URLs.

| File | `title` | Content from the old page |
|---|---|---|
| `about.md` | Raymond Xu | Hero tagline; two About paragraphs; credential chips; contact paragraph (heading "Collaboration"); `## Education` (3 entries); `## Skills` (6 `###` groups) |
| `research.md` | Research Projects | Section heading and intro; 6 projects, each `##` title, tag and status line, lede, body, methods line, partners line |
| `experience.md` | Experience | `## Work` (4 roles, newest first); `## Volunteer` (3 roles) |
| `publications.md` | Publications | "First-author work" note; 6 entries, Xu in bold |
| `talks.md` | Talks | 6 presentations |
| `awards.md` | Awards | The three award items, plus "1st place, Geotechnical Capstone Design (CIV E 489)" |

For the LSTM project, the status line reads "Published", and the last item of the partners line ("journal manuscript in preparation") becomes a "Published" link to the paper.

- [ ] **Step 1: Add tests**

```python
PAGES = ["/"] + MENU[:5]
ALLOWED_CHANGES  # normalized-substring keys of old blocks that may differ, each with a reason:
#   the two About paragraphs (typos "emthusiast" -> "enthusiast", "meet" -> "meets")
#   "Draft summary — send me the specifics" (removed)
#   the LSTM card-meta and LSTM publication entry (now published, new title)
#   the four stat-strip items (dropped)
#   p "Edmonton, Alberta · Canada" (now the sidebar location)
#   h3 "Professional practice", "Conference papers", "Selected presentations",
#     "Awards & service" (replaced by page titles and the Work/Volunteer headings)

class Content(unittest.TestCase):
    def test_old_content_carried_over(self):
        # parse `git show 25ab75e:index.html` with html.parser; for every h3, h4, li, p,
        # span.card-tag and span.tl-when inside <main> (skip p.kicker, and skip an li
        # that contains an h4, whose children are checked instead): norm(block) must be
        # a substring of the concatenated text(u) for u in PAGES, unless allowed.
        self.assertEqual(missing, [])

    def test_content_on_the_right_page(self):
        for url, s in [("/", "M.Eng. Civil Engineering"), ("/research/", "Beaver dam"),
                       ("/experience/", "BGC Engineering"), ("/experience/", "VP Communications"),
                       ("/publications/", "Critical State Line"), ("/talks/", "Upperbound 2024"),
                       ("/awards/", "Falling Walls Lab")]:
            self.assertIn(norm(s), text(url))

    def test_lstm_published_and_typos_fixed(self):
        for url in ["/research/", "/publications/"]:
            self.assertIn("researchgate.net/publication/417857049", page(url))
            self.assertIn(norm("Published"), text(url))
        everything = "".join(text(u) for u in PAGES)
        for bad in ["emthusiast", "manuscript in preparation", "Manuscript in review",
                    "Draft summary", "Snowmelt-Dominated Headwater Watersheds of"]:
            self.assertNotIn(norm(bad), everything)
```

- [ ] **Step 2: Build and test.** Expected: the three new tests FAIL.
- [ ] **Step 3: Write the six pages** per the table. Markdown only; no inline styles. Replace the full-width comma in the SLIDE paragraph. Keep volunteer details (dates, "led a 5-person team", podcast).
- [ ] **Step 4: Build and test.** Expected: 6 tests OK.
- [ ] **Step 5: Commit** `feat: move portfolio content to template pages`.

---

### Task 3: Banner and layout

**Files:**
- Create: `_includes/banner.html`, `_sass/_custom.scss`, `images/banner.jpg`
- Modify: `_layouts/default.html` (include banner directly after the masthead), `assets/css/main.scss` (`@import "custom";` last), `tests/check_site.py`

**Interfaces:**
- Produces: `<div class="site-banner"><img ...></div>` on every page; `_sass/_custom.scss` for Task 4's grid.

- [ ] **Step 1: Add test** `test_banner_on_every_page`: for each of `PAGES`, `class="site-banner"` appears once, after `class="masthead"`, and `_site/images/banner.jpg` exists.
- [ ] **Step 2: Build and test.** Expected: FAIL.
- [ ] **Step 3: Implement.** `banner.jpg`: generated 1600×400, plain `#1f6f8b`, centred "Banner photo". Image has `alt=""`. Styles: full width, `height: 280px`, `160px` below 600 px, `object-fit: cover`. Override the sidebar at `min-width: $sidebar-screen-min-width`: `position: sticky; top: $masthead-height; height: auto; max-height: calc(100vh - #{$masthead-height}); padding-top: 1em`.
- [ ] **Step 4: Build and test.** Expected: 7 tests OK.
- [ ] **Step 5: Look at it.** Run `sh tools/preview.sh` in the background; in Chrome at 1440 px and 390 px, scroll `/` and `/research/` top to bottom. Expected: Review Focus items 1 and 2 hold. Fix `_custom.scss` if not. Stop the server.
- [ ] **Step 6: Commit** `feat: add banner photo below menu`.

---

### Task 4: Journey, Hobbies and the photo tool

**Files:**
- Create: `_includes/photo-grid.html`, `_pages/journey.md`, `_pages/hobbies.md`, `_data/journey.yml`, `_data/hobbies.yml`, `images/journey/placeholder-{1..4}.jpg`, `images/hobbies/placeholder-{1..6}.jpg`, `tools/prepare_photo.py`, `tests/test_prepare_photo.py`
- Modify: `_sass/_custom.scss`, `tests/check_site.py`

**Interfaces:**
- Produces: `{% include photo-grid.html photos=LIST folder="journey" %}`; `journey.yml`: list of `{file, date, caption}`; `hobbies.yml`: list of `{title, text, photos: [{file, caption}]}`; `prepare(src: Path, dest: Path, max_px: int = 1600) -> None`; CLI `python3 tools/prepare_photo.py SRC DEST`.

- [ ] **Step 1: Write `tests/test_prepare_photo.py`**

```python
def test_prepare_rotates_strips_and_resizes(self):
    # make a 4000x2000 JPEG with EXIF Orientation=6 and a GPS IFD in a temp dir
    prepare(src, dest)
    out = Image.open(dest)
    self.assertEqual(out.size, (800, 1600))
    self.assertEqual(dict(out.getexif()), {})
    self.assertNotIn("xmp", out.info)

def test_prepare_does_not_enlarge(self):
    # 300x200 source stays (300, 200)
```

Also add to `check_site.py`: set `PAGES = ["/"] + MENU`; `test_galleries` asserts `/journey/` has 4 and `/hobbies/` 6 `<img>` tags with `/images/journey/` or `/images/hobbies/` sources and that `/journey/` text contains "My Academic Journey"; `test_internal_links_and_images_resolve` asserts every `href`/`src` starting with the site URL or `/` on every page in `PAGES` exists in `_site`.

- [ ] **Step 2: Run both test files** (after a build). Expected: FAIL.
- [ ] **Step 3: Implement `prepare`** with `ImageOps.exif_transpose`, then `thumbnail`, saving pixels only (no `exif`, `icc_profile` converted to RGB is acceptable). Refuse to overwrite `src`.
- [ ] **Step 4: Implement the grid and pages.** Grid renders nothing for an empty or missing list; each image links to itself (opens the theme's lightbox), has the caption as `alt` and visible text; responsive columns, minimum 220 px. Journey: `permalink: /journey/`, `title: "My Academic Journey"`, 4 entries with date "Date" and caption "Photo placeholder N". Hobbies: `title: "Hobbies"`, sections "Hobby 1" and "Hobby 2", 3 photos each, text "Description to come." Placeholders are generated 1200×800 labelled images.
- [ ] **Step 5: Build and run both test files.** Expected: all OK.
- [ ] **Step 6: Check empty data.** Temporarily set `journey.yml` to `[]` and remove one hobby's `photos`, build, confirm success, then restore with `git diff` showing no unintended change.
- [ ] **Step 7: Commit** `feat: add Journey and Hobbies galleries`.

---

### Task 5: Documentation and final check

**Files:**
- Modify: `README.md`, `profile/README.md`

- [ ] **Step 1: `profile/README.md`:** both the LinkedIn link and badge use the new address (badge label `LinkedIn-raymond--x`, same style as before); the LSTM row and publication entry say published, with the new title and link. Check: `grep -n 'raymond-x"\|in preparation' profile/README.md` finds no LSTM or old LinkedIn match.
- [ ] **Step 2: Rewrite `README.md`:** file map; how to add a project, publication and photo (using `tools/prepare_photo.py`, which must run before a photo is committed); replacing `images/avatar.png` and `images/banner.jpg`; build, preview and test commands; publishing by merging to `main`; template credit.
- [ ] **Step 3: Run** `sh tools/build.sh && python3 tests/check_site.py && python3 tests/test_prepare_photo.py`. Expected: all OK.
- [ ] **Step 4: Browser check** of all eight pages at 1440 px and 390 px, including menu button, CV link, one lightbox, and a console without errors.
- [ ] **Step 5: Commit** `docs: describe the new site layout`.
- [ ] **Step 6: Stop.** Leave the preview available and report to Raymond. Merging and pushing wait for approval.
