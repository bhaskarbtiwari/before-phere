# Before Phere website

Static site for the pre-marriage conversation brand. Hosted on GitLab Pages.

- Change the brand name, links or year: edit `brand.json` and commit. The pipeline rebuilds the site.
- Pages live in `src/`. `{{PLACEHOLDERS}}` are filled from `brand.json` by `build.py`.
- `src/quiz/` is the free couples quiz (runs fully in the browser; nothing is stored on a server).
