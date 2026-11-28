# rayofsunshine98.github.io

Personal research portfolio for **Raymond Xu** — machine learning for geohazards,
remote sensing, and water resources.

Static HTML/CSS/JS. No build step, no dependencies, no tracking.

## Files

| Path | Purpose |
|---|---|
| `index.html` | The whole page — all content lives here |
| `styles.css` | Design tokens, layout, light/dark themes, print styles |
| `script.js` | Theme toggle, sticky nav, section highlight, scroll reveal |
| `assets/` | Photo and CV PDF |
| `.nojekyll` | Tells GitHub Pages to serve files as-is |
| `profile/README.md` | Markdown version of the introduction (not used by the web page) |

## Publishing

This repo is named after the GitHub account, so Pages serves it at the root URL.

1. Create a repo on GitHub named exactly `Rayofsunshine98.github.io` (public).
2. Push `main`.
3. **Settings → Pages → Build and deployment → Source: Deploy from a branch**, branch `main`, folder `/ (root)`.
4. Live at <https://rayofsunshine98.github.io/> within a minute or two.

## Before publishing

- [ ] Add a headshot as `assets/raymond.jpg`, then swap the `<div class="avatar">` block in `index.html` for the `<img>` shown in the comment directly above it.
- [ ] Copy the CV PDF to `assets/Raymond_Xu_CV.pdf` (the hero and nav both link to it).
- [ ] Replace the placeholder text on the **Bayesian rock scour** card with the real project details.

## Local preview

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Custom domain later

Add a `CNAME` file containing the bare domain (e.g. `raymondxu.ca`), point a DNS
`ALIAS`/`A` record at GitHub Pages, and set the domain under Settings → Pages.
