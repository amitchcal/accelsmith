# AccelSmith website

Static site for accelsmith.com (AI and automation consulting, a brand of Vividha Enterprise Private Limited).
Plain HTML, CSS and JS. No framework, no build step for deployment. Fonts are self-hosted.

## Layout
- `public/` the site. This is what gets deployed.
- `tools/build.py` regenerates the HTML pages in `public/` from templates: `python3 tools/build.py`.
  Edit copy in `tools/build.py`, then rebuild. Styles are in `public/styles.css`, behaviour in `public/script.js`.
- `public/contact.php` audit-form handler for Hostinger (PHP mail to info@accelsmith.com).
- `public/insights/articles.json` article list for the Insights page. Empty list shows "Coming soon".
- `HOSTINGER.md` upload steps for production.

## Staging on Vercel
Import the repo in Vercel, Framework Preset "Other", no build command. `vercel.json` sets the output folder to `public`.
Note: Vercel does not run PHP, so the audit form's `contact.php` will not work on staging.
The form shows an error message there. Everything else works. Production runs on Hostinger.

## Before going live
Fill the `[bracketed]` placeholders in `public/privacy.html` and `public/terms.html`, and have both reviewed.
