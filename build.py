# -*- coding: utf-8 -*-
"""Builds the Brave Mind Body site.

  python3 build.py    writes two copies of the site:
    docs/   preview for GitHub Pages (relative links, not indexed by Google)
    dist/   live site for Cloudflare at www.bravemindbody.com (clean / and /en/ links)

All the words are in content.py (French and English). Styles are in src/style.css,
photos in src/img/.
"""
import os, shutil, html, hashlib, json, datetime
from content import T, BOOK, MENU, book_service, CALENDLY, TRAINING_PAGE, XFIT_MAPS, MAPS, SITE, PHONE, PHONE_TEL, EMAIL_MAUD, EMAIL_MAMOUN, SITE_MAMOUN

E = html.escape
PAGES = {"fr": "index.html", "en": "en/index.html"}
NOT_FOUND = {"fr": "404.html"}
CSSV = hashlib.sha1(open("src/style.css", "rb").read()).hexdigest()[:8]  # cache-buster for the stylesheet
TODAY = datetime.date.today().isoformat()


class Build:
    def __init__(self, out, clean):
        self.out, self.clean = out, clean

    def link(self, frm, to):
        if self.clean:
            return "/" + to.replace("index.html", "")
        return os.path.relpath(to, os.path.dirname(frm) or ".")

    def asset(self, frm, p):
        return "/" + p if self.clean else os.path.relpath(p, os.path.dirname(frm) or ".")

    # ------------------------------------------------------------ pieces
    def head(self, frm, lang, title, desc, canonical=None, alternates=True):
        a = lambda p: self.asset(frm, p)
        robots = '' if self.clean else '<meta name="robots" content="noindex">\n'
        alt = ""
        if alternates:
            alt = (f'<link rel="alternate" hreflang="fr" href="{SITE}/"><link rel="alternate" hreflang="en" href="{SITE}/en/">'
                   f'<link rel="alternate" hreflang="x-default" href="{SITE}/">')
        canon = f'<link rel="canonical" href="{canonical}">' if canonical else ""
        return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{robots}{canon}{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="Brave Mind Body">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}/img/og.jpg"><meta property="og:locale" content="{"fr_CA" if lang == "fr" else "en_CA"}">
<meta name="theme-color" content="#F6F0E6">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&amp;family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a("style.css")}?v={CSSV}">
<link rel="icon" type="image/png" href="{a("favicon.png")}"><link rel="apple-touch-icon" href="{a("img/icon-180.png")}">
'''

    def header(self, frm, lang, t, home=True):
        other = "en" if lang == "fr" else "fr"
        base = "" if home else self.link(frm, PAGES[lang])
        nav = "".join(f'<a href="{base}#{i}">{E(l)}</a>' for i, l in t["nav"])
        return f'''<a class="skip" href="#main">{E(t["skip"])}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{base}#top"><img src="{self.asset(frm, "img/logo.png")}" alt="Brave Mind Body" width="88" height="44"></a>
    <nav class="nav" id="nav" aria-label="{E(t["menu"])}">{nav}</nav>
    <div class="tools">
      <a class="lang" href="{self.link(frm, PAGES[other])}" hreflang="{other}" lang="{other}" aria-label="{E(t["other_label"])}">{t["other"]}</a>
      <a class="btn btn-dark" href="{base}#reserver">{E(t["book"])}</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{E(t["menu"])}</button>
    </div>
  </div>
</header>
'''

    def footer(self, frm, lang, t):
        other = "en" if lang == "fr" else "fr"
        return f'''<footer class="foot" id="contact">
  <div class="wrap">
    <div class="foot-grid">
      <div><img class="foot-logo" src="{self.asset(frm, "img/logo.png")}" alt="Brave Mind Body" width="176" height="88" loading="lazy"><p class="foot-p">{E(t["ft_p"])}</p></div>
      <div><h2>Maud Verney</h2><p class="small">{E(t["maud"]["role"])}</p><a href="mailto:{EMAIL_MAUD}">{EMAIL_MAUD}</a><a href="{BOOK["maud"]}" target="_blank" rel="noopener">{E(t["book_online"])}</a></div>
      <div><h2>Mamoun Bennani</h2><p class="small">{E(t["mamoun"]["role"])}</p><a href="mailto:{EMAIL_MAMOUN}">{EMAIL_MAMOUN}</a><a href="{SITE_MAMOUN[lang]}">mamounbennani.com</a></div>
      <div><h2>{E(t["ft_studio"])}</h2><span>Studio 101-A</span><span>{E(t["street"])}</span><span>Montréal (Québec)</span><a href="tel:{PHONE_TEL}">{PHONE}</a></div>
    </div>
    <div class="foot-base"><span>© {datetime.date.today().year} Brave Mind Body · Montréal</span><a href="{self.link(frm, PAGES[other])}" lang="{other}" hreflang="{other}">{E(t["other_label"])}</a></div>
  </div>
</footer>
'''

    SCRIPT = '''<script>
{
  const b = document.querySelector('.menu-btn'), n = document.getElementById('nav');
  if (b && n) {
    b.addEventListener('click', () => { const o = n.classList.toggle('open'); b.setAttribute('aria-expanded', o); });
    n.addEventListener('click', e => { if (e.target.tagName === 'A') { n.classList.remove('open'); b.setAttribute('aria-expanded', false); } });
  }
  const hero = document.querySelector('.hero'), bar = document.querySelector('.bookbar'), foot = document.querySelector('.foot');
  if (hero && bar && 'IntersectionObserver' in window) {
    let pastHero = false, atFoot = false;
    const set = () => bar.classList.toggle('show', pastHero && !atFoot);
    new IntersectionObserver(([e]) => { pastHero = !e.isIntersecting; set(); }).observe(hero);
    if (foot) new IntersectionObserver(([e]) => { atFoot = e.isIntersecting; set(); }).observe(foot);
  }
}
</script>
'''

    # ------------------------------------------------------------ home page
    def home(self, lang):
        t = T[lang]; frm = PAGES[lang]
        img = lambda f: self.asset(frm, "img/" + f)
        ext = 'target="_blank" rel="noopener"'
        canon = SITE + ("/" if lang == "fr" else "/en/")

        pillars = "".join(f'<div><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in t["pillars"])
        photos = "".join(f'<img src="{img(f)}" alt="{E(a)}" loading="lazy" decoding="async">' for f, a in t["photos"])

        def prices(rows):
            return "".join(f'<div><dt>{E(d)}</dt><dd>{E(p)}</dd></div>' for d, p in rows)

        def book_links(who):
            if who == "both":
                return (f'<a class="text-link" href="{BOOK["maud"]}" {ext}>{E(t["with_maud"])}</a>'
                        f'<a class="text-link" href="{BOOK["mamoun"]}" {ext}>{E(t["with_mamoun"])}</a>')
            return f'<a class="text-link" href="{BOOK[who]}" {ext}>{E(t["book_with"][who])}</a>'

        cares = "".join(
            f'<article class="care"><p class="who">{E(t["who"][w])}</p><h3>{E(n)}</h3><p class="care-p">{E(d)}</p>'
            f'<div class="care-links">{book_links(w)}</div></article>'
            for w, n, d in t["services"])
        tr = t["training"]
        cares += (f'<article class="care care-train"><p class="who">{E(tr["who"])}</p><h3>{E(tr["h"])}</h3><p class="care-p">{E(tr["p"])}</p>'
                  f'<div class="care-links"><a class="text-link" href="{CALENDLY}" {ext}>{E(tr["cta"])}</a>'
                  f'<a class="text-link" href="{TRAINING_PAGE[lang]}">{E(tr["more"])}</a></div></article>')

        faq = "".join(f'<details><summary>{E(q)}</summary><div class="answer">{a}</div></details>'
                      for q, a in t["faq"])
        faq = (faq.replace("{BOOK_MAUD}", BOOK["maud"]).replace("{BOOK_MAMOUN}", BOOK["mamoun"]).replace("{MAPS}", MAPS)
               .replace("{CALENDLY}", CALENDLY).replace("{XFIT_MAPS}", XFIT_MAPS))

        facts = "".join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in t["facts"])

        def menu(key):
            first = "Maud" if key == "maud" else "Mamoun"
            groups = []
            for fr_name, en_name, rows in MENU[key]:
                name = fr_name if lang == "fr" else en_name
                chips = "".join(
                    f'<a class="chip" href="{book_service(key, sid)}" {ext} aria-label="{E(t["book"])} : {E(name)}, {mins} min, {price_txt(price)}">'
                    f'<span class="chip-d">{mins} min</span><span class="chip-p">{price_txt(price)}</span></a>'
                    for mins, price, sid in rows)
                groups.append(f'<div class="svc-group"><p class="svc-name">{E(name)}</p><div class="chips">{chips}</div></div>')
            if key == "mamoun":
                tr = t["training"]
                chips = "".join(f'<a class="chip" href="{CALENDLY}" {ext} aria-label="{E(tr["cta"])} : {E(tr["menu_name"])}, {E(a)} {E(b)}">'
                                f'<span class="chip-d">{E(a)}</span><span class="chip-p">{E(b)}</span></a>' for a, b in tr["chips"])
                groups.append(f'<div class="svc-group"><p class="svc-name">{E(tr["menu_name"])}</p><div class="chips">{chips}</div>'
                              f'<p class="small chip-note">{E(tr["chip_note"])} <a href="{CALENDLY}" {ext}>{E(tr["cta"])}</a></p></div>')
            return "".join(groups)

        def price_txt(p):
            return f"{p} $" if lang == "fr" else f"${p}"

        def person(key, name, portrait, site_link):
            p = t[key]
            first = "Maud" if key == "maud" else "Mamoun"
            all_txt = f"Toutes les disponibilités de {first}" if lang == "fr" else f"All of {first}’s openings"
            site = f'<a class="text-link" href="{site_link}">{E(t["his_site"])}</a>' if site_link else ""
            return f'''<article class="person" id="{key}">
        <img src="{img(portrait)}" alt="{E(p["alt"])}" loading="lazy" width="880" height="880">
        <div class="person-body">
          <h3>{name}</h3>
          <p class="role">{E(p["role"])}</p>
          <p class="desc">{E(p["desc"])}</p>
          <p class="small">{E(t["menu_label"])}</p>
          <div class="menu">{menu(key)}</div>
          <div class="btns"><a class="btn btn-dark" href="{BOOK[key]}" {ext}>{E(t["book_with"][key])}</a>{site}</div>
        </div>
      </article>'''

        ld = {
            "@context": "https://schema.org", "@type": "HealthAndBeautyBusiness", "@id": SITE + "/#studio",
            "name": "Brave Mind Body", "url": SITE + "/", "image": SITE + "/img/og.jpg", "logo": SITE + "/img/logo.png",
            "description": t["desc"], "telephone": "+14388682805", "priceRange": "$$",
            "address": {"@type": "PostalAddress", "streetAddress": "350 boulevard Saint-Joseph E, studio 101-A",
                        "addressLocality": "Montréal", "addressRegion": "QC", "addressCountry": "CA"},
            "areaServed": "Plateau-Mont-Royal, Montréal",
            "employee": [
                {"@type": "Person", "name": "Maud Verney", "jobTitle": "Massothérapeute (RMPQ)", "email": EMAIL_MAUD},
                {"@type": "Person", "name": "Mamoun Bennani", "jobTitle": "Massothérapeute (RMPQ)", "url": "https://www.mamounbennani.com/"},
            ],
            "potentialAction": {"@type": "ReserveAction", "target": BOOK["studio"]},
        }

        return self.head(frm, lang, t["title"], t["desc"], canon) + f'''<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{self.header(frm, lang, t)}
<main id="main">
<section class="hero" id="top">
  <div class="hero-frame">
  <img class="hero-img" src="{img("hero-duo.jpg")}" alt="{E(t["hero_alt"])}" width="2010" height="1336" fetchpriority="high">
  <div class="wrap">
    <div class="hero-text">
      <p class="kicker">{E(t["kicker"])}</p>
      <h1>{E(t["h1"])}</h1>
      <div class="btns">
        <a class="btn btn-cream" href="{BOOK["maud"]}" {ext}>{E(t["book_with"]["maud"])}</a>
        <a class="btn btn-light" href="{BOOK["mamoun"]}" {ext}>{E(t["book_with"]["mamoun"])}</a>
      </div>
      <p class="where">{E(t["where"])}</p>
    </div>
  </div>
  </div>
</section>

<section class="welcome sec">
  <div class="wrap">
    <img class="welcome-mark" src="{img("logo.png")}" alt="" width="120" height="60" loading="lazy">
    <p>{E(t["intro"])}</p>
  </div>
</section>

<section class="sand sec" id="approche">
  <div class="wrap">
    <div class="split"><h2 class="h2">{E(t["ap_h"])}</h2><p class="lead">{E(t["ap_lead"])}</p></div>
    <div class="pillars">{pillars}</div>
  </div>
</section>

<section class="sec" id="reserver">
  <div class="wrap">
    <div class="intro-block"><h2 class="h2">{E(t["pp_h"])}</h2><p class="lead">{E(t["pp_lead"])}</p></div>
    <div class="people">
      {person("maud", "Maud Verney", "maud-portrait.jpg", None)}
      {person("mamoun", "Mamoun Bennani", "mamoun-portrait.jpg", SITE_MAMOUN[lang])}
    </div>
    <p class="small note">{E(t["receipts"])}</p>
  </div>
</section>

<section class="band" aria-label="{E(t["photos_label"])}"><div class="wrap photos">{photos}</div></section>

<section class="services sec" id="soins">
  <div class="wrap">
    <div class="split"><h2 class="h2">{E(t["sv_h"])}</h2><p class="lead">{E(t["sv_lead"])}</p></div>
    <div class="cares">{cares}</div>
  </div>
</section>

<section class="forest studio sec" id="studio">
  <div class="wrap">
    <img src="{img("studio-room.jpg")}" alt="{E(t["st_alt"])}" loading="lazy" width="1400" height="1050">
    <div class="txt">
      <h2 class="h2">{E(t["st_h"])}</h2>
      <p class="lead">{E(t["st_lead"])}</p>
      <dl class="facts">{facts}</dl>
      <div class="btns"><a class="btn btn-light" href="{MAPS}" {ext}>{E(t["directions"])}</a></div>
    </div>
  </div>
</section>

<section class="sand sec" id="faq">
  <div class="wrap faq-wrap">
    <div class="faq-side"><h2 class="h2">{E(t["faq_h"])}</h2><p class="lead">{E(t["faq_lead"])}</p></div>
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="more sec" id="ateliers">
  <div class="wrap">
    <div class="workshop">
      <img src="{img("workshop.jpg")}" alt="{E(t["ws_alt"])}" loading="lazy" width="1138" height="640">
      <div><h2>{E(t["ws_h"])}</h2><p class="lead">{E(t["ws_p"])}</p><a class="text-link" href="mailto:{EMAIL_MAMOUN}?cc={EMAIL_MAUD}&amp;subject={E(t["ws_subject"])}">{E(t["ws_link"])}</a></div>
    </div>
    <div class="reach">
      <h2>{E(t["ct_h"])}</h2>
      <p class="lead">{E(t["ct_p"])}</p>
      <a class="reach-line" href="tel:{PHONE_TEL}"><span>{E(t["ct_phone"])}</span>{PHONE}</a>
      <a class="reach-line" href="mailto:{EMAIL_MAUD}"><span>Maud</span>{EMAIL_MAUD}</a>
      <a class="reach-line" href="mailto:{EMAIL_MAMOUN}"><span>Mamoun</span>{EMAIL_MAMOUN}</a>
    </div>
  </div>
</section>
</main>

{self.footer(frm, lang, t)}
<div class="bookbar" aria-label="{E(t["book_bar"])}">
  <span class="bb-label">{E(t["book_bar"])}</span>
  <a class="btn btn-cream" href="{BOOK["maud"]}" {ext}>Maud</a>
  <a class="btn btn-light" href="{BOOK["mamoun"]}" {ext}>Mamoun</a>
</div>
{self.SCRIPT}</body>
</html>
'''

    # ------------------------------------------------------------ 404
    def not_found(self):
        frm = "404.html"; fr, en = T["fr"], T["en"]
        home_fr = "/" if self.clean else "index.html"
        home_en = "/en/" if self.clean else "en/index.html"
        return self.head(frm, "fr", "Page introuvable · Brave Mind Body", fr["desc"], None, alternates=False) + f'''<meta name="robots" content="noindex">
</head>
<body>
{self.header(frm, "fr", fr, home=False)}
<main id="main" class="sec lost">
  <div class="wrap">
    <img src="{self.asset(frm, "img/logo.png")}" alt="" width="160" height="80">
    <h1 class="h2">Cette page n’existe plus.</h1>
    <p class="lead">Le site de Brave a changé. Tout se trouve maintenant sur une seule page.</p>
    <div class="btns"><a class="btn btn-dark" href="{home_fr}">Retour à l’accueil</a><a class="btn btn-line" href="{home_en}" lang="en">English site</a></div>
  </div>
</main>
{self.footer(frm, "fr", fr)}
{self.SCRIPT}</body>
</html>
'''

    # ------------------------------------------------------------ write
    def run(self):
        if os.path.exists(self.out):
            shutil.rmtree(self.out)
        shutil.copytree("src", self.out)
        files = {p: self.home(l) for l, p in PAGES.items()}
        files["404.html"] = self.not_found()
        if self.clean:
            files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n"
            urls = "".join(
                f'<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod>'
                f'<xhtml:link rel="alternate" hreflang="fr" href="{SITE}/"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/></url>'
                for u in ("/", "/en/"))
            files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                    f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
        else:
            files["robots.txt"] = "User-agent: *\nDisallow: /\n"
            files[".nojekyll"] = ""
        for path, text in files.items():
            p = os.path.join(self.out, path)
            os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(text)
        print("built", self.out, "(live)" if self.clean else "(preview)")


if __name__ == "__main__":
    Build("docs", clean=False).run()
    Build("dist", clean=True).run()
