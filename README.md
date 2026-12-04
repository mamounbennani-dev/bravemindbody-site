# Brave Mind Body — site

New website for Brave Mind Body, the studio shared by Maud Verney and Mamoun Bennani (studio 101-A, 350 boul. Saint-Joseph E, Montréal).

- Content (French and English) lives in `build.py`, styles in `src/style.css`, photos in `src/img/`.
- `python3 build.py` rebuilds the site into `docs/` (served by GitHub Pages as a preview).
- `python3 build.py --clean` builds with clean `/` and `/en/` links, for the final domain.
