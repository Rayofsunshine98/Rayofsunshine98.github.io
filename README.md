# rayofsunshine98.github.io

Personal research portfolio for **Raymond Xu**: machine learning for geohazards,
remote sensing, and water resources. Built with Jekyll on the
[Academic Pages](https://academicpages.github.io/) theme and served by GitHub Pages.

## Where things are

| Path | Purpose |
|---|---|
| `_pages/` | Page text: `about.md` (home), `research.md`, `experience.md`, `publications.md`, `talks.md`, `awards.md`, `journey.md`, `hobbies.md` |
| `_config.yml` | Name, sidebar details and links |
| `_data/navigation.yml` | Top menu |
| `_data/journey.yml`, `_data/hobbies.yml` | Photo lists |
| `images/` | `profile.jpg` (profile picture), `avatar.png` (browser tab icon), banner and gallery photos |
| `assets/Raymond_Xu_CV.pdf` | CV linked in the sidebar |
| `_sass/_custom.scss` | Banner, sidebar and photo grid styles |
| `_includes/`, `_layouts/`, `_sass/`, `assets/` | Theme files |
| `profile/README.md` | Markdown version of the introduction (not part of the website) |
| `tools/`, `tests/` | Build, preview, photo preparation and checks |

Everything in this repository is public, including files left out of the website.

## Common changes

**Add a research project:** in `_pages/research.md`, copy an existing block from
its `##` heading to the next one and edit it.

**Add a publication or talk:** add a line to `_pages/publications.md` or
`_pages/talks.md`.

**Add a photo:** prepare it first. This turns it upright, shrinks it and removes
location and other metadata. Never commit a photo straight from a camera or phone.

```bash
python3 tools/prepare_photo.py ~/Pictures/photo.jpg images/journey/field-2026.jpg
```

Then add an entry to `_data/journey.yml` or `_data/hobbies.yml`. Each photo can
have a `caption` and a short `description`. The tool needs
Pillow (`pip install pillow`). Convert iPhone `.heic` files first:
`sips -s format jpeg photo.heic --out photo.jpg`.

**Replace the profile picture:** crop your photo square, then save it over
`images/profile.jpg`:
`python3 tools/prepare_photo.py ~/Pictures/headshot.jpg images/profile.jpg`.
The browser tab icon is a separate file, `images/avatar.png`.

**Replace the banner:** prepare your photo and save it over `images/banner.jpg`
(a wide photo; the top and bottom are cropped).

**Replace placeholders:** the Hobbies photos and text are placeholders until you
change them.

## Preview and check

Docker must be running. The first build downloads Ruby and the site's packages.

```bash
sh tools/preview.sh          # http://localhost:4000, Ctrl+C to stop
sh tools/build.sh            # build into _site/
python3 tests/check_site.py  # check the built site (build first, after any preview)
python3 tests/test_prepare_photo.py
```

Restart the preview after editing `_config.yml`. Some editors' changes are not
picked up inside Docker; restart the preview if a change does not appear.

`tests/check_site.py` compares the site with the original one-page version and
expects six Hobbies photos. Update it when you deliberately remove or
reword that content.

## Publishing

GitHub Pages builds the `main` branch, folder `/`, at
<https://rayofsunshine98.github.io/>. Merging into `main` and pushing publishes
the site within a few minutes.

## Credits

Theme: [Academic Pages](https://github.com/academicpages/academicpages.github.io),
based on [Minimal Mistakes](https://mademistakes.com/work/minimal-mistakes-jekyll-theme/)
by Michael Rose (MIT licence, see `LICENSE-academicpages`). Layout files were taken
from [iinemo/iinemo.github.io](https://github.com/IINemo/iinemo.github.io).
