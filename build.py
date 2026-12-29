# -*- coding: utf-8 -*-
"""Builds the Brave Mind Body site.

  python3 build.py    writes two copies of the site:
    docs/   preview for GitHub Pages (relative links, hidden from Google)
    dist/   live site for Cloudflare at www.bravemindbody.com (clean addresses)

Words: content.py (home and shared) and pages.py (treatments, approach, questions, blog).
Styles: src/style.css. Photos: src/img/.
"""
import os, re, shutil, html, hashlib, json, datetime
from content import (T, BOOK, MENU, book, CALENDLY, TRAINING_PAGE, XFIT_MAPS, MAPS, SITE,
                     PHONE, PHONE_TEL, EMAIL_MAUD, EMAIL_MAMOUN, SITE_MAMOUN, SITE_MAUD)
from pages import TREATMENTS, APPROACH, FAQ_PAGE, BLOG, POSTS, CONDITIONS, PRIVACY

E = html.escape
LANGS = ("fr", "en")
CSSV = hashlib.sha1(open("src/style.css", "rb").read()).hexdigest()[:8]
TODAY = datetime.date.today().isoformat()
EXT = 'target="_blank" rel="noopener"'
TREAT = {t["key"]: t for t in TREATMENTS + CONDITIONS}
PORTRAIT = {"maud": "maud-portrait-v3.jpg", "mamoun": "mamoun-portrait-v2.jpg"}
LLMS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "llms.txt"), encoding="utf-8").read()
GMB_MAUD = "https://www.google.com/maps/place/?q=place_id:ChIJnyfGxn8byUwRyjY4zaYhK9Q"
GMB_MAMOUN = "https://www.google.com/maps?cid=11642148420572315637"
WORK = {"maud": "work-maud.jpg", "mamoun": "work-mamoun.jpg"}
WORK_ALT = {"fr": {"maud": "Maud travaille le dos d’une cliente avec l’avant-bras", "mamoun": "Mamoun masse le dos d’un client dans la lumière chaude du studio"}, "en": {"maud": "Maud working on a client’s back with her forearm", "mamoun": "Mamoun giving a back massage in the warm light of the studio"}}
FULLNAME = {"maud": "Maud Verney", "mamoun": "Mamoun Bennani"}
MONTHS_FR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

# ------------------------------------------------------------------ page addresses
PATHS = {
    "home": {"fr": "index.html", "en": "en/index.html"},
    "soins": {"fr": T["fr"]["soins_page"]["slug"] + ".html", "en": "en/" + T["en"]["soins_page"]["slug"] + ".html"},
    "approche": {"fr": APPROACH["fr"]["slug"] + ".html", "en": "en/" + APPROACH["en"]["slug"] + ".html"},
    "faq": {"fr": FAQ_PAGE["fr"]["slug"] + ".html", "en": "en/" + FAQ_PAGE["en"]["slug"] + ".html"},
    "blog": {"fr": BLOG["fr"]["slug"] + "/index.html", "en": "en/" + BLOG["en"]["slug"] + "/index.html"},
    "privacy": {"fr": PRIVACY["fr"]["slug"] + ".html", "en": "en/" + PRIVACY["en"]["slug"] + ".html"},
}
for _t in TREATMENTS + CONDITIONS:
    PATHS[_t["key"]] = {"fr": _t["fr"]["slug"] + ".html", "en": "en/" + _t["en"]["slug"] + ".html"}
for _p in POSTS:
    PATHS[_p["key"]] = {"fr": BLOG["fr"]["slug"] + "/" + _p["fr"]["slug"] + ".html",
                        "en": "en/" + BLOG["en"]["slug"] + "/" + _p["en"]["slug"] + ".html"}

# How a page is named when linked from inside a sentence
LINK_LABEL = {
    "fr": {"approche": "notre approche", "t-profonds": "massage en profondeur", "t-myofascial": "relâchement myofascial",
           "t-prenatal": "massage prénatal", "t-nerveux": "massage pour le système nerveux", "t-thai": "massage thaï",
           "c-tete": "les maux de tête de tension", "soins": "Soins et tarifs", "c-dos": "le mal de dos", "c-nuque": "la nuque et les épaules", "c-chronique": "la douleur chronique"},
    "en": {"approche": "our approach", "t-profonds": "deep tissue massage", "t-myofascial": "myofascial release",
           "t-prenatal": "prenatal massage", "t-nerveux": "nervous system massage", "t-thai": "Thai massage",
           "c-tete": "tension headaches", "soins": "Treatments", "c-dos": "back pain", "c-nuque": "neck and shoulders", "c-chronique": "chronic pain"},
}
for _p in POSTS:
    LINK_LABEL["fr"][_p["key"]] = "« " + _p["fr"]["title"] + " »"
    LINK_LABEL["en"][_p["key"]] = "“" + _p["en"]["title"] + "”"


def clean_path(path):
    path = path[:-len("index.html")] if path.endswith("index.html") else path[:-len(".html")]
    return "/" + path


def absolute(key, lang):
    return SITE + clean_path(PATHS[key][lang])


def price_txt(p, lang):
    return f"{p} $" if lang == "fr" else f"${p}"


class Site:
    def __init__(self, out, clean):
        self.out, self.clean = out, clean
        self.files = {}

    # ---------------------------------------------------------------- links
    def url(self, frm, key, lang, anchor=""):
        to = PATHS[key][lang]
        href = clean_path(to) if self.clean else os.path.relpath(to, os.path.dirname(frm) or ".")
        return href + anchor

    def asset(self, frm, p):
        return "/" + p if self.clean else os.path.relpath(p, os.path.dirname(frm) or ".")

    def text(self, frm, lang, s, raw=False):
        """Escape a paragraph and turn {link:KEY}, {BOOK_*}, {CALENDLY}... into real links."""
        out = s if raw else E(s)
        def repl(m):
            key = m.group(1)
            return f'<a href="{self.url(frm, key, lang)}">{E(LINK_LABEL[lang][key])}</a>'
        out = re.sub(r"\{link:([a-z0-9-]+)\}", repl, out)
        return (out.replace("{BOOK_MAUD}", book("maud", lang)).replace("{BOOK_MAMOUN}", book("mamoun", lang))
                   .replace("{MAPS}", MAPS).replace("{CALENDLY}", CALENDLY).replace("{XFIT_MAPS}", XFIT_MAPS))

    def blocks(self, frm, lang, sections, h="h2"):
        out = []
        for title, paras in sections:
            if title:
                out.append(f"<{h}>{E(title)}</{h}>")
            for para in paras:
                if isinstance(para, tuple) and para[0] == "ul":
                    out.append("<ul>" + "".join(f"<li>{self.text(frm, lang, li)}</li>" for li in para[1]) + "</ul>")
                else:
                    out.append(f"<p>{self.text(frm, lang, para)}</p>")
        return "\n".join(out)

    # ---------------------------------------------------------------- shell
    def head(self, frm, lang, key, title, desc, image="og.jpg", ld=None, noindex=False):
        a = lambda p: self.asset(frm, p)
        robots = '<meta name="robots" content="noindex">\n' if (noindex or not self.clean) else ""
        alts = canon = ""
        if key:
            canon = f'<link rel="canonical" href="{absolute(key, lang)}">\n'
            alts = (f'<link rel="alternate" hreflang="fr" href="{absolute(key, "fr")}">'
                    f'<link rel="alternate" hreflang="en" href="{absolute(key, "en")}">'
                    f'<link rel="alternate" hreflang="x-default" href="{absolute(key, "fr")}">\n')
        lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
        return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{robots}{canon}{alts}<meta property="og:type" content="website"><meta property="og:site_name" content="Brave Mind Body">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}/img/{image}"><meta property="og:locale" content="{"fr_CA" if lang == "fr" else "en_CA"}">
<meta name="theme-color" content="#F6F0E6">
<link rel="preload" href="{self.asset(frm, "fonts/newsreader.woff2")}" as="font" type="font/woff2" crossorigin><link rel="preload" href="{self.asset(frm, "fonts/inter.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a("style.css")}?v={CSSV}">
<link rel="icon" type="image/png" href="{a("favicon.png")}"><link rel="apple-touch-icon" href="{a("img/icon-180.png")}">
{lds}</head>
<body>
'''

    def header(self, frm, lang, key, current=None):
        t = T[lang]; other = "en" if lang == "fr" else "fr"
        items = []
        for target, label in t["nav"]:
            if target.startswith("#"):
                href = target
            elif "#" in target:
                k, anc = target.split("#")
                href = self.url(frm, k, lang, "#" + anc)
            else:
                href = self.url(frm, target, lang)
            cur = ' aria-current="page"' if target == current else ""
            items.append(f'<a href="{href}"{cur}>{E(label)}</a>')
        switch = self.url(frm, key or "home", other)
        return f'''<a class="skip" href="#main">{E(t["skip"])}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{self.url(frm, "home", lang)}"><img src="{self.asset(frm, "img/logo.png")}" alt="Brave Mind Body" width="88" height="44"></a>
    <nav class="nav" id="nav" aria-label="{E(t["menu"])}">{"".join(items)}</nav>
    <div class="tools">
      <a class="lang" href="{switch}" hreflang="{other}" lang="{other}" aria-label="{t["other"]} ({E(t["other_label"])})">{t["other"]}</a>
      <a class="btn btn-dark" href="{self.url(frm, "home", lang, "#reserver")}">{E(t["book"])}</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{E(t["menu"])}</button>
    </div>
  </div>
</header>
'''

    def footer(self, frm, lang, key):
        t = T[lang]; other = "en" if lang == "fr" else "fr"
        treat_links = "".join(f'<a href="{self.url(frm, tr["key"], lang)}">{E(tr[lang]["nav"])}</a>' for tr in TREATMENTS)
        return f'''<footer class="foot" id="contact">
  <div class="wrap">
    <div class="foot-grid">
      <div><img class="foot-logo" src="{self.asset(frm, "img/logo.png")}" alt="Brave Mind Body" width="176" height="88" loading="lazy"><p class="foot-p">{E(t["ft_p"])}</p></div>
      <div><h2>Maud Verney</h2><p class="small">{E(t["maud"]["role"])}</p><a href="mailto:{EMAIL_MAUD}">{EMAIL_MAUD}</a><a href="{book("maud", lang)}" {EXT}>{E(t["book_online"])}</a><a href="{SITE_MAUD[lang]}">{E(t["her_site"])}</a></div>
      <div><h2>Mamoun Bennani</h2><p class="small">{E(t["mamoun"]["role"])}</p><a href="mailto:{EMAIL_MAMOUN}">{EMAIL_MAMOUN}</a><a href="{book("mamoun", lang)}" {EXT}>{E(t["book_online"])}</a><a href="{SITE_MAMOUN[lang]}">mamounbennani.com</a></div>
      <div><h2>{E(t["ft_studio"])}</h2><span>Studio 101-A</span><span>{E(t["street"])}</span><span>Montréal (Québec)</span><a href="tel:{PHONE_TEL}">{PHONE}</a></div>
    </div>
    <nav class="foot-links" aria-label="{E(t["sv_h"])}"><a href="{self.url(frm, "soins", lang)}">{E(t["sv_h"])}</a>{treat_links}<a href="{self.url(frm, "approche", lang)}">{E(APPROACH[lang]["nav"])}</a><a href="{self.url(frm, "blog", lang)}">{E(BLOG[lang]["nav"])}</a><a href="{self.url(frm, "faq", lang)}">{E(FAQ_PAGE[lang]["nav"])}</a></nav>
    <div class="foot-base"><span>© {datetime.date.today().year} Brave Mind Body · Montréal · <a href="{self.url(frm, "privacy", lang)}">{E(PRIVACY[lang]["nav"])}</a></span><a href="{self.url(frm, key or "home", other)}" lang="{other}" hreflang="{other}">{E(t["other_label"])}</a></div>
  </div>
</footer>
<aside class="bookbar" aria-label="{"Réservation rapide" if lang == "fr" else "Quick booking"}">
  <span class="bb-label">{E(t["book_bar"])}</span>
  <a class="btn btn-cream" href="{book("maud", lang)}" {EXT}>Maud</a>
  <a class="btn btn-light" href="{book("mamoun", lang)}" {EXT}>Mamoun</a>
</aside>
<script>
{{
  // counts clicks on booking and contact links (no cookies, no personal data)
  const kind = (a) => {{ const h = a.getAttribute('href') || '';
    if (/gorendezvous/i.test(h)) return /4127156/.test(h) ? 'book_maud' : /150102/.test(h) ? 'book_mamoun' : 'book_studio';
    if (/^tel:/i.test(h)) return 'call'; if (/^mailto:/i.test(h)) return 'email';
    if (/google\\.[a-z.]+\\/maps|maps\\.app|maps\\.google/i.test(h)) return 'directions';
    if (/mamounbennani\\.com.*(entrainement|personal-training)/i.test(h)) return 'training';
    if (/mamounbennani\\.com/i.test(h)) return 'mamoun_site'; return ''; }};
  const sendEv = (k) => {{ try {{ const body = JSON.stringify({{k, p: location.pathname}}); if (navigator.sendBeacon) navigator.sendBeacon('/__e', new Blob([body], {{type: 'application/json'}})); else fetch('/__e', {{method: 'POST', body, keepalive: true, headers: {{'content-type': 'application/json'}}}}); }} catch (e) {{}} }};
  document.addEventListener('click', e => {{ const a = e.target.closest && e.target.closest('a[href]'); if (a) {{ const k = kind(a); if (k) sendEv(k); }} }}, true);
  document.addEventListener('submit', e => {{ const f = e.target; if (f && f.matches) sendEv(f.matches('form.chooser') ? 'chooser' : 'contact_form'); }}, true);
  const b = document.querySelector('.menu-btn'), n = document.getElementById('nav');
  if (b && n) {{
    b.addEventListener('click', () => {{ const o = n.classList.toggle('open'); b.setAttribute('aria-expanded', o); }});
    n.addEventListener('click', e => {{ if (e.target.tagName === 'A') {{ n.classList.remove('open'); b.setAttribute('aria-expanded', false); }} }});
  }}
  document.querySelectorAll('form.chooser').forEach(f => {{
    const d = JSON.parse(f.dataset.brave), out = f.querySelector('.ch-out');
    const esc = s => String(s).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
    f.addEventListener('submit', e => {{
      e.preventDefault();
      const r = (f.querySelector('input[name=r]:checked') || {{}}).value, p = (f.querySelector('input[name=p]:checked') || {{}}).value;
      if (!r || !p) {{ out.innerHTML = '<p class="small">' + esc(d.l.pick) + '</p>'; return; }}
      let t = {{tension: 't-profonds', raideur: 't-myofascial', stress: 't-nerveux', grossesse: 't-prenatal', sport: 't-profonds'}}[r];
      let w = p === 'doux' ? 'maud' : (p === 'ferme' || p === 'habille') ? 'mamoun' : (r === 'sport' ? 'mamoun' : 'both');
      if (p === 'habille' && r !== 'grossesse') t = 't-thai';
      let note = '';
      if (r === 'grossesse') {{ note = d.l.prenatal; w = 'maud'; }}
      const btn = (who) => '<a class="btn btn-dark" target="_blank" rel="noopener" href="' + esc(d.b[who]) + '">' + esc(who === 'maud' ? d.l.bm : d.l.bn) + '</a>';
      const books = w === 'both' ? btn('maud') + btn('mamoun') + '<a class="text-link" target="_blank" rel="noopener" href="' + esc(d.b.studio) + '">' + esc(d.l.first) + '</a>' : btn(w);
      out.innerHTML = '<div class="ch-result"><p class="small">' + esc(d.l.result) + '</p><p class="ch-what"><a href="' + esc(d.t[t].url) + '">' + esc(d.t[t].name) + '</a> ' + esc(d.l.with) + ' ' + esc(d.w[w]) + '</p>'
        + (note ? '<p class="small">' + esc(note) + '</p>' : '') + '<div class="btns">' + books + '<a class="text-link" href="' + esc(d.t[t].url) + '">' + esc(d.l.see) + '</a></div></div>';
      out.querySelector('a').focus();
    }});
  }});
  const first = document.querySelector('main section'), bar = document.querySelector('.bookbar'), foot = document.querySelector('.foot');
  if (first && bar && 'IntersectionObserver' in window) {{
    let past = false, atFoot = false;
    const set = () => bar.classList.toggle('show', past && !atFoot);
    new IntersectionObserver(([e]) => {{ past = !e.isIntersecting; set(); }}).observe(first);
    if (foot) new IntersectionObserver(([e]) => {{ atFoot = e.isIntersecting; set(); }}).observe(foot);
  }}
}}
</script>
</body>
</html>
'''

    def page(self, key, lang, title, desc, body, current=None, image="og.jpg", ld=None, noindex=False):
        known = key in PATHS
        frm = PATHS[key][lang] if known else key
        self.files[frm] = (self.head(frm, lang, key if known else None, title, desc, image, ld, noindex)
                           + self.header(frm, lang, key if known else None, current)
                           + f'<main id="main">\n{body(frm)}\n</main>\n'
                           + self.footer(frm, lang, key if known else None))

    def crumbs(self, frm, lang, trail):
        t = T[lang]
        parts = [f'<a href="{self.url(frm, "home", lang)}">{E(t["home"])}</a>']
        for k, label in trail[:-1]:
            parts.append(f'<a href="{self.url(frm, k, lang)}">{E(label)}</a>')
        parts.append(f'<span aria-current="page">{E(trail[-1][1])}</span>')
        sep = ' <span aria-hidden="true">/</span> '
        label = "Fil d’Ariane" if lang == "fr" else "Breadcrumb"
        return f'<nav class="crumbs" aria-label="{label}">{sep.join(parts)}</nav>'

    def crumbs_ld(self, lang, trail):
        items = [{"@type": "ListItem", "position": 1, "name": T[lang]["home"], "item": absolute("home", lang)}]
        for i, (k, label) in enumerate(trail, start=2):
            items.append({"@type": "ListItem", "position": i, "name": label, "item": absolute(k, lang)})
        return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

    # ---------------------------------------------------------------- pieces
    def menu(self, lang, key, groups=None, extra=()):
        t = T[lang]; out = []
        for i, (fr_name, en_name, rows) in enumerate(MENU[key]):
            if groups is not None and i not in groups:
                continue
            name = fr_name if lang == "fr" else en_name
            chips = "".join(
                f'<a class="chip" href="{book(key, lang, sid)}" {EXT}><span class="visually-hidden">{E(t["book"])}, {E(name)}, </span>'
                f'<span class="chip-d">{mins} min</span> <span class="chip-p">{price_txt(price, lang)}</span></a>'
                for mins, price, sid in rows)
            out.append(f'<div class="svc-group"><p class="svc-name">{E(name)}</p><div class="chips">{chips}</div></div>')
        for who, label, price in extra:
            if who != key:
                continue
            out.append(f'<div class="svc-group"><div class="chips"><a class="chip chip-wide" href="{book(who, lang)}" {EXT}>'
                       f'<span class="chip-d">{E(label[lang])}</span><span class="chip-p">{E(price[lang])}</span></a></div></div>')
        if groups is None and key == "mamoun":
            tr = t["training"]
            chips = "".join(f'<a class="chip" href="{CALENDLY}" {EXT} ><span class="visually-hidden">{E(tr["cta"])}, {E(tr["menu_name"])}, </span>'
                            f'<span class="chip-d">{E(a)}</span> <span class="chip-p">{E(b)}</span></a>' for a, b in tr["chips"])
            out.append(f'<div class="svc-group"><p class="svc-name">{E(tr["menu_name"])}</p><div class="chips">{chips}</div>'
                       f'<p class="small chip-note">{E(tr["chip_note"])} <a href="{CALENDLY}" {EXT}>{E(tr["cta"])}</a></p></div>')
        if out:
            out.append(f'<p class="small chip-note">{"Taxes incluses." if lang == "fr" else "Taxes included."}</p>')
        return "".join(out)

    def person(self, frm, lang, key):
        t = T[lang]; p = t[key]
        site = f'<a class="text-link" href="{SITE_MAMOUN[lang]}">{E(t["his_site"])}</a>' if key == "mamoun" else f'<a class="text-link" href="{SITE_MAUD[lang]}">{E(t["her_site"])}</a>'
        return f'''<article class="person" id="{key}">
        <img src="{self.asset(frm, "img/" + PORTRAIT[key])}" alt="{E(p["alt"])}" loading="lazy" width="880" height="880">
        <div class="person-body">
          <h3>{FULLNAME[key]}</h3>
          <p class="role">{E(p["role"])}</p>
          <p class="desc">{E(p["desc"])}</p>
          <p class="small">{E(t["menu_label"])}</p>
          <div class="menu">{self.menu(lang, key)}</div>
          <div class="btns"><a class="btn btn-dark" href="{book(key, lang)}" {EXT}>{E(t["book_with"][key])}</a>{site}</div>
        </div>
      </article>'''

    def treatment_cards(self, frm, lang):
        t = T[lang]; cards = []
        for key, who, line in t["home_cards"]:
            tr = TREAT[key][lang]
            cards.append(f'<a class="care care-link" href="{self.url(frm, key, lang)}"><p class="who">{E(t["who"][who])}</p>'
                         f'<h3>{E(tr["h1"])}</h3><p class="care-p">{E(line)}</p><span class="more">{E(t["more"])} <span aria-hidden="true">→</span></span></a>')
        tr = t["training"]
        cards.append(f'<a class="care care-link" href="{TRAINING_PAGE[lang]}"><p class="who">{E(tr["who"])}</p>'
                     f'<h3>{E(tr["h"])}</h3><p class="care-p">{E(tr["p"])}</p><span class="more">{E(t["more"])} <span aria-hidden="true">→</span></span></a>')
        return f'<div class="cares cares-6">{"".join(cards)}</div>'

    def chooser(self, frm, lang):
        """Two questions that suggest a treatment and a practitioner. Brave's own tool: it helps people choose between Maud and Mamoun."""
        c = T[lang]["ch"]; t = T[lang]
        data = {
            "t": {k: {"name": TREAT[k][lang]["h1"], "url": self.url(frm, k, lang)} for k in TREAT},
            "b": {w: book(w, lang) for w in ("maud", "mamoun", "studio")},
            "w": {"maud": "Maud", "mamoun": "Mamoun", "both": c["either"]},
            "l": {"with": c["with_"], "see": c["see"], "result": c["result"], "only": c["only_maud"], "prenatal": c["prenatal_note"], "undressed": c["undressed_note"], "first": c["first"],
                  "pick": c["pick"], "bm": t["book_with"]["maud"], "bn": t["book_with"]["mamoun"]},
        }
        q1 = "".join(f'<label class="opt"><input type="radio" name="r" value="{k}"><span>{E(v)}</span></label>' for k, v in c["r"])
        q2 = "".join(f'<label class="opt"><input type="radio" name="p" value="{k}"><span>{E(v)}</span></label>' for k, v in c["p"])
        return f'''<form class="chooser" data-brave='{E(json.dumps(data, ensure_ascii=False), quote=True)}'>
      <h3>{E(c["h"])}</h3>
      <p class="ch-intro">{E(t["pp_lead"])}</p>
      <div class="ch-grid">
        <fieldset><legend>{E(c["q1"])}</legend>{q1}</fieldset>
        <fieldset><legend>{E(c["q2"])}</legend>{q2}</fieldset>
      </div>
      <button class="btn btn-dark" type="submit">{E(c["go"])}</button>
      <div class="ch-out" aria-live="polite"></div>
    </form>'''

    def faq_list(self, frm, lang, items):
        return "".join(f'<details><summary>{E(q)}</summary><div class="answer">{self.text(frm, lang, a, raw=True)}</div></details>' for q, a in items)

    def faq_ld(self, lang, items):
        strip = lambda s: re.sub(r"<[^>]+>", "", re.sub(r"\{[A-Z_]+\}|\{link:[a-z0-9-]+\}", "", s))
        return {"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}

    def post_cards(self, frm, lang, posts):
        b = BLOG[lang]
        return "".join(
            f'<a class="post-card" href="{self.url(frm, p["key"], lang)}"><img src="{self.asset(frm, "img/" + p["img"])}" alt="" loading="lazy" width="1340" height="893">'
            f'<div><h3>{E(p[lang]["title"])}</h3><p>{E(p[lang]["desc"])}</p><span class="more">{E(b["read"])} <span aria-hidden="true">→</span></span></div></a>'
            for p in posts)

    def cta(self, frm, lang, heading):
        t = T[lang]
        return f'''<section class="cta-band sec"><div class="wrap">
  <h2 class="h2">{E(heading)}</h2>
  <div class="btns"><a class="btn btn-cream" href="{book("maud", lang)}" {EXT}>{E(t["book_with"]["maud"])}</a><a class="btn btn-light" href="{book("mamoun", lang)}" {EXT}>{E(t["book_with"]["mamoun"])}</a></div>
  <p class="small">{E(t["receipts"])}</p>
</div></section>'''

    def cond_links(self, frm, lang):
        label = "Vous consultez pour" if lang == "fr" else "You’re coming in for"
        links = "".join(f'<a href="{self.url(frm, c["key"], lang)}">{E(c[lang]["nav"])}</a>' for c in CONDITIONS)
        return f'<nav class="conds" aria-label="{E(label)}"><span class="conds-label">{E(label)}</span>{links}</nav>'

    # ---------------------------------------------------------------- pages
    def home(self, lang):
        t = T[lang]; h = t["hero2"]
        def body(frm):
            img = lambda f: self.asset(frm, "img/" + f)
            facts = "".join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in t["facts"])
            rows = "".join(
                f'<a class="soin" href="{self.url(frm, key, lang)}"><span class="soin-name">{E(TREAT[key][lang]["h1"])}</span>'
                f'<span class="soin-line">{E(line)}</span><span class="soin-who">{E(t["who"][who])}</span><span class="soin-go" aria-hidden="true">→</span></a>'
                for key, who, line in t["home_cards"])
            def duo_col(key):
                p = t[key]
                return (f'<div class="duo-col"><img class="duo-face duo-{key}" src="{img(WORK[key])}" alt="{E(WORK_ALT[lang][key])}" width="1040" height="1040" loading="lazy"><h3>{FULLNAME[key]}</h3><p class="role">{E(p["role"])}</p><p class="desc">{E(p["short"])}</p>'
                        f'<div class="btns"><a class="btn btn-dark btn-xl" href="{book(key, lang)}" {EXT}>{E(t["book_with"][key])}</a>'
                        f'<a class="text-link" href="{self.url(frm, "soins", lang, "#" + key)}">{E(t["prices_link"])} →</a></div></div>')
            return f'''<section class="hero2" id="top">
  <div class="h2-panel">
    <div class="h2-inner">
      <p class="h2-place">{E(h["place"])}</p>
      <h1><span class="h2-big">{E(h["h1"])}</span><span class="h2-sub">{E(h["sub"])}</span></h1>
      <p class="h2-line">{E(h["line"])}</p>
      <div class="h2-book">
        <a class="btn btn-xl btn-cream" href="{book("maud", lang)}" {EXT}>{E(t["book_with"]["maud"])}</a>
        <a class="btn btn-xl btn-clay" href="{book("mamoun", lang)}" {EXT}>{E(t["book_with"]["mamoun"])}</a>
      </div>
      <a class="first-free" href="{book("studio", lang)}" {EXT}>{E(t["first_free"])} <span aria-hidden="true">→</span></a>
      <p class="h2-note">{E(h["note"])}<br>{E(t["where"])}</p>
    </div>
  </div>
  <div class="h2-faces">
    <img class="f-maud" src="{img("hero-face-maud.jpg")}" alt="{E(t["maud"]["alt"])}" width="900" height="1500" fetchpriority="high">
    <img class="f-mamoun" src="{img("hero-face-mamoun.jpg")}" alt="{E(t["mamoun"]["alt"])}" width="900" height="1500" fetchpriority="high">
  </div>
</section>

<section class="sec why-brave" id="bienvenue">
  <div class="wrap wb-grid">
    <div class="wb-head">
      <img class="welcome-mark" src="{img("logo.png")}" alt="" width="120" height="60" loading="lazy">
      <h2 class="h2">{E(t["welcome"]["h"])}</h2>
    </div>
    <div class="wb-text">
      <p class="wb-lead">{E(t["welcome"]["paras"][0])}</p>
      {"".join(f'<p>{E(x)}</p>' for x in t["welcome"]["paras"][1:])}
      <p class="wb-close">{E(t["welcome"]["close"])}</p>
      <a class="text-link" href="{self.url(frm, "approche", lang)}">{E(t["ap_more"])} →</a>
    </div>
  </div>
</section>

<section class="sec soins-home" id="soins">
  <div class="wrap">
    <div class="split"><h2 class="h2">{E(t["expertise"]["h"])}</h2><p class="lead">{E(t["expertise"]["p"])}</p></div>
    <p class="list-label">{E(t["soins_label"])}</p>
    <nav class="soins" aria-label="{E(t["soins_label"])}">{rows}</nav>
    {self.cond_links(frm, lang)}
    <p class="small soins-more"><a href="{TRAINING_PAGE[lang]}">{E(t["training_line"])} →</a> · <a href="{self.url(frm, "soins", lang)}">{E(t["others"])} →</a></p>
  </div>
</section>

<section class="sand sec" id="reserver">
  <div class="wrap">
    <div class="split"><h2 class="h2">{E(t["duo_intro"]["h"])}</h2><p class="lead">{E(t["duo_intro"]["p"])}</p></div>
    <div class="duo">{duo_col("maud")}{duo_col("mamoun")}</div>
    <ul class="trust">{"".join(f"<li>{E(x)}</li>" for x in t["trust"])}</ul>
    <div class="home-chooser">{self.chooser(frm, lang)}</div>
  </div>
</section>

<section class="forest studio sec" id="studio">
  <div class="wrap">
    <img src="{img("studio-hands-v2.jpg")}" alt="{E(t["st_alt"])}" loading="lazy" width="1400" height="1050">
    <div class="txt">
      <h2 class="h2">{E(t["st_h"])}</h2>
      <p class="lead">{E(t["st_lead"])}</p>
      <dl class="facts">{facts}</dl>
      <div class="btns"><a class="btn btn-light" href="{MAPS}" {EXT}>{E(t["directions"])}</a></div>
    </div>
  </div>
</section>'''
        ld = {"@context": "https://schema.org", "@type": "HealthAndBeautyBusiness", "@id": SITE + "/#studio",
              "name": "Brave Mind Body", "url": SITE + "/", "image": SITE + "/img/og.jpg", "logo": SITE + "/img/logo.png",
              "description": t["desc"], "telephone": "+14388682805", "priceRange": "$$",
              "address": {"@type": "PostalAddress", "streetAddress": "350 boulevard Saint-Joseph E, studio 101-A",
                          "addressLocality": "Montréal", "addressRegion": "QC", "postalCode": "H2T 1J4", "addressCountry": "CA"},
              "geo": {"@type": "GeoCoordinates", "latitude": 45.5255539, "longitude": -73.5881476},
              "hasMap": MAPS,
              "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "20:00"}],
              "areaServed": [{"@type": "Place", "name": n} for n in ["Plateau-Mont-Royal", "Mile End", "Outremont", "Rosemont", "Montréal"]],
              "knowsLanguage": ["fr", "en"],
              "sameAs": [GMB_MAUD, GMB_MAMOUN],
              "employee": [{"@type": "Person", "name": "Maud Verney", "jobTitle": "Massothérapeute (RMPQ)", "sameAs": [GMB_MAUD]},
                           {"@type": "Person", "name": "Mamoun Bennani", "jobTitle": "Massothérapeute (RMPQ) et entraîneur certifié (NSCA)", "url": "https://www.mamounbennani.com/", "sameAs": ["https://www.mamounbennani.com/", GMB_MAMOUN]}],
              "potentialAction": {"@type": "ReserveAction", "target": BOOK["studio"]}}
        self.page("home", lang, t["title"], t["desc"], body, ld=[ld])

    def soins(self, lang):
        t = T[lang]; sp = t["soins_page"]
        def body(frm):
            return f'''<section class="page-head sec"><div class="wrap">
  {self.crumbs(frm, lang, [("soins", sp["h1"])])}
  <h1 class="h1">{E(sp["h1"])}</h1>
  <p class="lead">{E(sp["lead"])}</p>
</div></section>
<section class="sec tight"><div class="wrap"><h2 class="visually-hidden">{E(sp["h1"])}</h2>{self.treatment_cards(frm, lang)}{self.cond_links(frm, lang)}{self.chooser(frm, lang)}</div></section>
<section class="sec" id="tarifs"><div class="wrap">
  <div class="intro-block"><h2 class="h2">{E(t["pp_h"])}</h2><p class="lead">{E(t["pp_lead"])}</p></div>
  <div class="people">{self.person(frm, lang, "maud")}{self.person(frm, lang, "mamoun")}</div>
  <p class="small note">{E(t["receipts"])}</p>
</div></section>'''
        self.page("soins", lang, sp["title"], sp["desc"], body, current="soins",
                  ld=[self.crumbs_ld(lang, [("soins", sp["h1"])])])

    def treatment(self, tr, lang):
        t = T[lang]; c = tr[lang]; key = tr["key"]; sp = t["soins_page"]
        trail = [("soins", sp["h1"]), (key, c["h1"])]
        who_txt = t["who"]["both"] if len(tr["who"]) > 1 else FULLNAME[tr["who"][0]]
        def body(frm):
            img = lambda f: self.asset(frm, "img/" + f)
            boxes = []
            for who in tr["who"]:
                boxes.append(f'''<div class="book-who">
          <div class="bw-head"><img src="{img(PORTRAIT[who])}" alt="" width="64" height="64" loading="lazy"><div><p class="bw-name">{FULLNAME[who]}</p><p class="small">{E(t[who]["role"])}</p></div></div>
          <div class="menu">{self.menu(lang, who, tr["menu"].get(who, []), tr.get("extra", ()))}</div>
          <a class="text-link" href="{book(who, lang)}" {EXT}>{E(t["book_with"][who])}</a>
        </div>''')
            related = "".join(f'<a href="{self.url(frm, o["key"], lang)}">{E(o[lang]["h1"])}</a>' for o in TREATMENTS if o["key"] != key)
            return f'''<section class="page-hero sec"><div class="wrap">
  <div class="ph-text">
    {self.crumbs(frm, lang, trail)}
    <h1 class="h1">{E(c["h1"])}</h1>
    <p class="lead">{E(c["lead"])}</p>
    <p class="who">{E(who_txt)}</p>
  </div>
  <img class="ph-img" src="{img(tr["img"])}" alt="{E(c["alt"])}" width="{tr["img_w"]}" height="{tr["img_h"]}">
</div></section>

<section class="sec tight"><div class="wrap article-grid">
  <div class="prose">{self.blocks(frm, lang, c["sections"])}
    <h2>{E(t["faq_short"])}</h2>
    <div class="faq faq-inline">{self.faq_list(frm, lang, c["faq"])}</div>
  </div>
  <aside class="book-box" aria-label="{E(t["book_h"])}">
    <h2>{E(t["book_h"])}</h2>
    <p class="small">{E(t["book_note"])}</p>
    {"".join(boxes)}
    <p class="small">{E(t["receipts"])}</p>
  </aside>
</div></section>

<section class="sand sec tight"><div class="wrap">
  <h2 class="h3">{E(t["related"])}</h2>
  <nav class="related" aria-label="{E(t["related"])}">{related}<a href="{self.url(frm, "soins", lang)}">{E(t["others"])} →</a></nav>
</div></section>
{self.cta(frm, lang, APPROACH[lang]["cta_h"])}'''
        svc = {"@context": "https://schema.org", "@type": "Service", "name": c["h1"], "description": c["desc"],
               "url": absolute(key, lang), "areaServed": "Montréal",
               "provider": {"@type": "HealthAndBeautyBusiness", "@id": SITE + "/#studio", "name": "Brave Mind Body"}}
        self.page(key, lang, c["title"], c["desc"], body, current="soins",
                  ld=[svc, self.faq_ld(lang, c["faq"]), self.crumbs_ld(lang, trail)])

    def approach(self, lang):
        a = APPROACH[lang]
        def body(frm):
            return f'''<section class="page-hero sec"><div class="wrap">
  <div class="ph-text">
    {self.crumbs(frm, lang, [("approche", a["nav"])])}
    <p class="kicker">{E(a["kicker"])}</p>
    <h1 class="h1">{E(a["h1"])}</h1>
    <p class="lead">{E(a["lead"])}</p>
  </div>
  <img class="ph-img ph-wide" src="{self.asset(frm, "img/hero-maud-v2.jpg")}" alt="" width="1344" height="896">
</div></section>
<section class="sec tight"><div class="wrap"><div class="prose prose-center">{self.blocks(frm, lang, a["sections"])}</div></div></section>
<section class="sand sec" id="equipe"><div class="wrap">
  <h2 class="h2" style="margin-bottom:40px">{"Qui nous sommes" if lang == "fr" else "Who we are"}</h2>
  <div class="team">{"".join(f'''<article class="member"><img src="{self.asset(frm, "img/" + PORTRAIT[k])}" alt="{E(T[lang][k]["alt"])}" width="880" height="880" loading="lazy">
    <div><h3>{FULLNAME[k]}</h3><p class="role">{E(T[lang][k]["role"])}</p><p class="desc">{E(T[lang][k]["desc"])}</p>
    <div class="btns"><a class="btn btn-dark" href="{book(k, lang)}" {EXT}>{E(T[lang]["book_with"][k])}</a><a class="text-link" href="{self.url(frm, "soins", lang, "#" + k)}">{E(T[lang]["prices_link"])} →</a></div></div></article>''' for k in ("maud", "mamoun"))}</div>
</div></section>
{self.cta(frm, lang, a["cta_h"])}'''
        self.page("approche", lang, a["title"], a["desc"], body, current="approche", image="hero-maud-v2.jpg",
                  ld=[self.crumbs_ld(lang, [("approche", a["nav"])])])

    def faq(self, lang):
        f = FAQ_PAGE[lang]; t = T[lang]
        def body(frm):
            return f'''<section class="page-head sec"><div class="wrap">
  {self.crumbs(frm, lang, [("faq", f["h1"])])}
  <h1 class="h1">{E(f["h1"])}</h1>
  <p class="lead">{E(f["lead"])}</p>
</div></section>
<section class="sec tight"><div class="wrap"><div class="faq faq-page">{self.faq_list(frm, lang, t["faq"])}</div></div></section>
{self.cta(frm, lang, APPROACH[lang]["cta_h"])}'''
        self.page("faq", lang, f["title"], f["desc"], body, current="faq",
                  ld=[self.faq_ld(lang, t["faq"]), self.crumbs_ld(lang, [("faq", f["h1"])])])

    def privacy(self, lang):
        d = PRIVACY[lang]
        def body(frm):
            secs = "".join(f'<h2>{E(h)}</h2>{html_}' for h, html_ in d["sections"])
            return f'''<section class="page-head sec"><div class="wrap">
  <h1 class="h1">{E(d["h1"])}</h1>
  <p class="small">{E(d["updated"])}</p>
</div></section>
<section class="sec tight"><div class="wrap"><div class="prose">{secs}</div></div></section>'''
        self.page("privacy", lang, d["title"], d["desc"], body)

    def blog(self, lang):
        b = BLOG[lang]
        def body(frm):
            return f'''<section class="page-head sec"><div class="wrap">
  {self.crumbs(frm, lang, [("blog", b["h1"])])}
  <h1 class="h1">{E(b["h1"])}</h1>
  <p class="lead">{E(b["lead"])}</p>
</div></section>
<section class="sec tight"><div class="wrap"><h2 class="visually-hidden">{E(b["h1"])}</h2><div class="posts">{self.post_cards(frm, lang, POSTS)}</div></div></section>'''
        self.page("blog", lang, b["title"], b["desc"], body, current="blog",
                  ld=[self.crumbs_ld(lang, [("blog", b["h1"])])])

    def post(self, p, lang):
        b = BLOG[lang]; c = p[lang]; key = p["key"]
        trail = [("blog", b["h1"]), (key, c["title"])]
        d = datetime.date.fromisoformat(p["date"])
        date_txt = f"{d.day} {MONTHS_FR[d.month - 1]} {d.year}" if lang == "fr" else f"{MONTHS_EN[d.month - 1]} {d.day}, {d.year}"
        def body(frm):
            others = [o for o in POSTS if o["key"] != key]
            return f'''<article>
<section class="page-head sec"><div class="wrap narrow">
  {self.crumbs(frm, lang, trail)}
  <h1 class="h1">{E(c["title"])}</h1>
  <p class="lead">{E(c["lead"])}</p>
  <p class="small">{E(b["by"])} · <time datetime="{p["date"]}">{date_txt}</time></p>
</div></section>
<section class="sec tight"><div class="wrap narrow">
  <img class="post-img" src="{self.asset(frm, "img/" + p["img"])}" alt="" width="1340" height="893">
  <div class="prose">{self.blocks(frm, lang, c["body"])}</div>
</div></section>
</article>
<section class="sand sec tight"><div class="wrap"><h2 class="h3">{E(T[lang]["blog_all"])}</h2><div class="posts">{self.post_cards(frm, lang, others)}</div></div></section>
{self.cta(frm, lang, APPROACH[lang]["cta_h"])}'''
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": c["title"], "description": c["desc"],
              "datePublished": p["date"], "inLanguage": lang, "url": absolute(key, lang), "image": SITE + "/img/" + p["img"],
              "author": [{"@type": "Person", "name": "Maud Verney"}, {"@type": "Person", "name": "Mamoun Bennani"}],
              "publisher": {"@type": "Organization", "name": "Brave Mind Body", "logo": {"@type": "ImageObject", "url": SITE + "/img/logo.png"}}}
        seo = c.get("seo", c["title"])
        self.page(key, lang, seo + (" · Brave" if len(seo) < 56 else ""), c["desc"], body, current="blog", image=p["img"],
                  ld=[ld, self.crumbs_ld(lang, trail)])

    def not_found(self):
        fr = T["fr"]
        def body(frm):
            return f'''<section class="sec lost"><div class="wrap">
    <img src="{self.asset(frm, "img/logo.png")}" alt="" width="160" height="80">
    <h1 class="h2">Cette page n’existe plus.</h1>
    <p class="lead">Le site de Brave a changé. Vous trouverez tout à partir de l’accueil ou de nos soins.</p>
    <div class="btns"><a class="btn btn-dark" href="{self.url(frm, "home", "fr")}">Retour à l’accueil</a><a class="btn btn-line" href="{self.url(frm, "soins", "fr")}">Nos soins</a><a class="btn btn-line" href="{self.url(frm, "home", "en")}" lang="en">English site</a></div>
</div></section>'''
        self.page("404.html", "fr", "Page introuvable · Brave Mind Body", fr["desc"], body, noindex=True)

    # ---------------------------------------------------------------- write
    def run(self):
        for lang in LANGS:
            self.home(lang); self.soins(lang); self.approach(lang); self.faq(lang); self.blog(lang); self.privacy(lang)
            for tr in TREATMENTS + CONDITIONS:
                self.treatment(tr, lang)
            for p in POSTS:
                self.post(p, lang)
        self.not_found()
        if self.clean:
            self.files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n"
            self.files["llms.txt"] = LLMS
            urls = "".join(
                f'<url><loc>{absolute(k, l)}</loc><lastmod>{TODAY}</lastmod>'
                f'<xhtml:link rel="alternate" hreflang="fr" href="{absolute(k, "fr")}"/><xhtml:link rel="alternate" hreflang="en" href="{absolute(k, "en")}"/></url>'
                for k in PATHS for l in LANGS)
            self.files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                         f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
        else:
            self.files["robots.txt"] = "User-agent: *\nDisallow: /\n"
            self.files[".nojekyll"] = ""
        if os.path.exists(self.out):
            shutil.rmtree(self.out)
        shutil.copytree("src", self.out)
        nb = "\u202f"
        for path in list(self.files):
            if path.endswith(".html") and not path.startswith("en/"):
                parts = re.split(r"(<script.*?</script>|<style.*?</style>|<[^>]+>)", self.files[path], flags=re.S)
                for i, part in enumerate(parts):
                    if part and not part.startswith("<"):
                        part = re.sub(r" ([:;!?»])", nb + r"\1", part)
                        parts[i] = re.sub(r"« ", "«" + nb, part)
                self.files[path] = "".join(parts)
        # Lighter photos: a .webp copy of every .jpg, used by the pages (the .jpg stays for link previews)
        try:
            from PIL import Image
        except ImportError:
            Image = None
        if Image:
            imgdir = os.path.join(self.out, "img")
            for f in os.listdir(imgdir):
                if f.lower().endswith(".jpg"):
                    Image.open(os.path.join(imgdir, f)).convert("RGB").save(os.path.join(imgdir, f[:-4] + ".webp"), "WEBP", quality=78, method=4)
            jpg_src = re.compile(r'((?:src|href)="[^"]*img/[^"]+?)\.jpg"')
            for path in list(self.files):
                if path.endswith(".html"):
                    self.files[path] = jpg_src.sub(r'\1.webp"', self.files[path])
            css = os.path.join(self.out, "style.css")
            if os.path.exists(css):
                with open(css, encoding="utf-8") as fh: c = fh.read()
                with open(css, "w", encoding="utf-8") as fh: fh.write(c.replace('img/hero-duo.jpg', 'img/hero-duo.webp'))
        for path, text in self.files.items():
            p = os.path.join(self.out, path)
            os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(text)
        pages = len([f for f in self.files if f.endswith(".html")])
        print(f"built {self.out}: {pages} pages", "(live)" if self.clean else "(preview)")


if __name__ == "__main__":
    Site("docs", clean=False).run()
    Site("dist", clean=True).run()
