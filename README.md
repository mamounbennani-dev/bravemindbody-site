# Brave Mind Body — site

The shared website of Maud Verney and Mamoun Bennani, massage therapists at Studio 101-A,
350 boulevard Saint-Joseph E, Montréal.

- **Words** (French and English): `content.py` (home page, booking links, prices) and `pages.py`
  (treatment pages, Approche, questions and blog articles). To add a blog article, copy one in `POSTS`.
- **Look**: `src/style.css`. **Photos**: `src/img/`.
- **Build**: `python3 build.py` writes two copies:
  - `docs/` — the preview on GitHub Pages (https://mamounbennani-dev.github.io/bravemindbody-site/), hidden from Google.
  - `dist/` — the live site for Cloudflare at www.bravemindbody.com, with sitemap, robots.txt and 404 page.

## Going live on bravemindbody.com (when Maud and Mamoun agree)

1. Add bravemindbody.com to Cloudflare and point its nameservers there (it is on Wix today).
2. In Cloudflare, create a Worker from this repository (it reads `wrangler.jsonc`).
3. Uncomment the `routes` in `wrangler.jsonc` and push.
4. `worker/index.js` sends the old Wix pages (/contact, /services-9, …) to the right place on the new site.
