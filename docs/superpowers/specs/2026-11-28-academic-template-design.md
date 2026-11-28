# Design: move the portfolio to the Academic Pages template

Date: 2026-11-28
Status: awaiting approval

## Intent

Re-format `rayofsunshine98.github.io` to match the layout of
<https://github.com/IINemo/iinemo.github.io>, with Raymond Xu's own content split
across top-menu tabs, a wide photo under the menu, and two new photo pages.

## Approaches

| Approach | Trade-off |
|---|---|
| **A. Use the Academic Pages template (chosen)** | Closest match and mostly Markdown editing; many more files, local preview needs Docker |
| B. Small Jekyll site imitating the layout | Easier to follow; only an approximation, mobile layout built from scratch |
| C. Plain HTML pages | No build tool; menu and sidebar repeated on every page |

A was chosen because the request is for this template.

## Goals

- Template layout: top menu, left profile sidebar, main content column.
- A horizontal banner photo below the top menu, on every page.
- Content from the current page is carried over to the tabs below.
- Adding a project, publication or photo means editing a text file.

## Non-goals

Blog, teaching, portfolio, student list, news feed, talk map, comments, analytics,
custom domain, publishing `profile/README.md` to the GitHub profile page.

## This has failed if

- Any of the template owner's text, photos, links or sample content appears.
- Current content goes missing without being listed here as dropped.
- The live site changes before Raymond approves a local preview.

## Pages

Menu: **Raymond Xu** (home) · Research Projects · Experience · Publications ·
Talks · Awards · Journey · Hobbies

| Page | URL | Content |
|---|---|---|
| Home | `/` | About paragraphs, licences and GPA, collaboration interests, Education (3 degrees), Skills (6 groups) |
| Research Projects | `/research/` | Section intro and the 6 projects, each with summary, methods and partners |
| Experience | `/experience/` | **Work** (BGC, Northwest Hydraulic Consultants, Wood, EPCOR), then **Volunteer** (Geotechnical Society of Edmonton, ENGGYAC, CSCE Edmonton) |
| Publications | `/publications/` | The 6 publications with their status |
| Talks | `/talks/` | The 6 presentations |
| Awards | `/awards/` | Falling Walls Lab, scholarships, Dean's Research Awards, other awards, capstone 1st place |
| Journey | `/journey/` | Photo grid of the academic journey, with date and caption |
| Hobbies | `/hobbies/` | One section per hobby: short text and photos |

"Journey" is the suggested name for "Photos of Academic Journey". It is short
enough for the menu; the page heading reads "My Academic Journey".

**Sidebar:** photo (initials "RX" until one is supplied), name, "M.Sc. Researcher,
University of Alberta", Edmonton, email, GitHub, LinkedIn, CV.

## How it is built

- Jekyll with Academic Pages files copied into this repo. Pages are Markdown in
  `_pages/`; menu in `_data/navigation.yml`; site details in `_config.yml`.
- Publications and talks are plain Markdown lists, not Jekyll collections.
- Journey photos are listed in `_data/journey.yml` (file, date, caption).
- Banner: `images/banner.jpg`, full width, cropped to a fixed height (shorter on
  phones). A plain colour block stands in until a photo is supplied.
- Photos go in `images/`, resized for the web with location and other metadata
  removed, because the repo is public.
- The CV stays at `assets/Raymond_Xu_CV.pdf` so its link keeps working.

## Constraints

- GitHub Pages builds from `main`, folder `/`, using its standard Jekyll build, so
  only its supported plugins can be used. `.nojekyll` must be removed.
- `profile/`, `docs/`, `README.md` and licence files are excluded from the built
  site. They remain visible in the public repository.
- The template's MIT notice is kept in `LICENSE-academicpages`. The existing
  `LICENSE` is unchanged.

## Removed

- `index.html`, `styles.css`, `script.js` (recoverable from Git history).
- The light/dark switch: the template files reviewed do not provide one.
- The statistics strip (publication, talk, year and country counts).
- Template sample posts, pages, files, images, notebooks, and its MathJax loader.
- Old in-page links such as `/#research` will no longer jump to a section.

## Housekeeping (builder's call)

- Rename `.githubignore` to `.gitignore` and stop tracking `.DS_Store`.
- Fix obvious typos in carried-over text ("emthusiast", "meet", a full-width
  comma), without rewording.
- Remove the visible note "Draft summary — send me the specifics..." from the rock
  scour project and keep its summary.

## Checks before publishing

- Work happens on a local branch; `main` is untouched until approval.
- The site builds in Docker without errors.
- Every tab and link opens, on desktop and phone widths.
- Old and new content are compared item by item.
- Raymond reviews the local preview. Nothing is pushed without a go-ahead.

## Decided by Raymond

1. **Placeholders** for the headshot, the banner photo, several Journey photos and
   several Hobbies photos. Journey and Hobbies stay in the menu with them. Real
   photos replace them later; use only photos that are fine to publish, including
   of other people in them.
2. **The LSTM paper is published.** Every mention, on the project and in
   Publications, says "Published" and links to
   <https://www.researchgate.net/publication/417857049_Configuration_over_Architecture_Deep_Learning_Models_for_Daily_Streamflow_Forecasting_in_Snowmelt-Dominated_Watersheds_of_Southwestern_Alberta>.
   The title follows that link ("Snowmelt-Dominated Watersheds", without
   "Headwater"). Authors and year stay as on the current page. No journal or venue
   is named: ResearchGate refused automated access, and one web search did not find
   the paper.
3. **LinkedIn** is `https://www.linkedin.com/in/raymond-x-30591a17b`, on the site
   and in `profile/README.md`, whose broken badge is repaired.
