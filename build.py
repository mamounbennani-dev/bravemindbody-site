# -*- coding: utf-8 -*-
"""Builds the Brave Mind Body site into ./dist

  python3 build.py           preview build (relative links, works anywhere)
  python3 build.py --clean   live build (clean / and /en/ links)
"""
import os, sys, shutil, html

CLEAN = "--clean" in sys.argv
OUT = "docs"
SITE = "https://www.bravemindbody.com"
E = html.escape

BOOK_MAMOUN = "https://www.gorendezvous.com/bookingwidget/?companyId=126434&eids=150102"
BOOK_MAUD = "#contact"   # TODO: Maud's booking link
MAPS = "https://www.google.com/maps/search/?api=1&query=350+boulevard+Saint-Joseph+E+Montreal+QC"

PAGES = {"fr": "index.html", "en": "en/index.html"}

import hashlib
CSSV = hashlib.sha1(open("src/style.css", "rb").read()).hexdigest()[:8]  # cache-buster for the stylesheet

def link(frm, to):
    if CLEAN:
        return "/" + to.replace("index.html", "")
    return os.path.relpath(to, os.path.dirname(frm) or ".")

def asset(frm, p):
    return "/" + p if CLEAN else os.path.relpath(p, os.path.dirname(frm) or ".")

# ---------------------------------------------------------------- content
T = {
"fr": dict(
  title="Brave Mind Body · Massothérapie dans le Plateau, Montréal",
  desc="Studio de massothérapie partagé par Maud Verney et Mamoun Bennani, massothérapeutes (RMPQ). Deep tissue, relâchement myofascial, prénatal, thaï. Près du métro Laurier.",
  skip="Aller au contenu", menu="Menu", book="Réserver", other="EN", other_label="English",
  nav=[("approche","Approche"),("praticiens","Maud et Mamoun"),("soins","Soins"),("studio","Le studio"),("contact","Contact")],
  kicker="Massothérapie dans le Plateau-Mont-Royal, à Montréal",
  h1="Rester là où le corps a quelque chose à dire.",
  intro="Brave, c’est le studio que partagent Maud Verney et Mamoun Bennani, massothérapeutes. Deux pratiques, deux sensibilités, une même façon d’écouter : en profondeur, sans forcer, avec vous.",
  book_maud="Réserver avec Maud", book_mamoun="Réserver avec Mamoun",
  where="350, boul. Saint-Joseph E · métro Laurier",
  hero_alt="Maud masse le haut du dos d’une cliente allongée, dans une salle aux murs vert sauge",
  hero_tag="Maud et Mamoun, au studio",
  ap_h="Ce que nous partageons",
  ap_lead="Nous n’avons pas forcément les mêmes clients, mais nous travaillons de la même façon. Que vous choisissiez Maud ou Mamoun, vous retrouverez ces quatre choses.",
  pillars=[
    ("Une approche non directive","On ne force pas le changement : on vous y accompagne. Vous savez ce que nous faisons et pourquoi, pour faire partie du processus."),
    ("Rester où ça coince","Nos techniques viennent du travail en profondeur (deep tissue, fascias). On prend le temps de rester avec l’inconfort, à votre rythme, jusqu’à ce que ça relâche."),
    ("La conscience du corps","On pose beaucoup de questions, pas seulement pour savoir, mais pour vous aider à sentir ce qui se passe dans votre corps et ce qu’il exprime."),
    ("Entre les séances","Le plus grand changement se fait dehors. Vous repartez avec une ou deux pistes simples pour continuer chez vous."),
  ],
  pp_h="Choisissez la personne qui vous convient",
  pp_lead="Certaines personnes préfèrent être traitées par une femme, d’autres par un homme ; certaines aiment un toucher plus enveloppant, d’autres plus direct. L’approche reste la même, le choix vous appartient.",
  maud_role="Massothérapeute (RMPQ)",
  maud_desc="La précision du toucher, entre douceur et profondeur. Maud s’intéresse au lien entre les tensions physiques et émotionnelles, et adapte chaque rendez-vous à la personne qu’elle a devant elle.",
  maud_tags="Thérapeutique · deep tissue · relâchement myofascial · prénatal et postnatal · détente · ventouses · enfants",
  maud_alt="Portrait de Maud Verney, souriante, devant des plantes",
  maud_site="Son site, bientôt",
  mamoun_role="Massothérapeute (RMPQ) et entraîneur",
  mamoun_desc="Calme et posé, Mamoun travaille en profondeur et relie le massage au mouvement : ce que le corps répète, on le comprend, puis on le renforce pour sortir des vieux schémas.",
  mamoun_tags="Deep tissue · sportif · thaï et étirements assistés · points gâchettes · entraînement",
  mamoun_alt="Portrait de Mamoun Bennani, souriant",
  photos_label="Au studio",
  photos=[("band-maud-neck.jpg","Les mains de Maud travaillent la nuque d’une cliente"),("band-mamoun-back.jpg","Mamoun travaille le dos d’un client en profondeur"),("band-maud-hands.jpg","Les mains de Maud posées sur le ventre d’une cliente"),("band-mamoun-stretch.jpg","Mamoun guide un étirement de l’épaule")],
  sv_h="Les soins",
  sv_lead="Chaque séance est faite sur mesure. Les tarifs et les disponibilités se trouvent dans la réservation de chacun.",
  sv_note="Reçus d’assurance pour tous les massages.",
  both="Maud et Mamoun",
  services=[
    ("Massage en profondeur (deep tissue)","both"),("Relâchement myofascial et fascias","both"),
    ("Massage thérapeutique","both"),("Régulation du système nerveux","both"),
    ("Massage prénatal et postnatal","maud"),("Détente et relaxation musculaire","maud"),
    ("Ventouses en silicone","maud"),("Massage pour enfants, dès 6 ans","maud"),
    ("Massage thaï et étirements assistés","mamoun"),("Entraînement personnel","mamoun"),
  ],
  st_h="Le studio",
  st_lead="Une seule salle, calme et chaleureuse. Lumière douce, bois clair, rien de superflu : un endroit pour déposer ce que vous portez.",
  st_alt="La salle de soins du studio 101-A : table de massage, lampes chaudes, planches d’anatomie",
  facts=[("Adresse","Studio 101-A, 350, boul. Saint-Joseph E, Montréal"),("Accès","4 minutes à pied du métro Laurier (ligne orange)"),("Assurances","Reçus fournis")],
  directions="Itinéraire",
  ws_h="Ateliers",
  ws_p="Des expériences en groupe autour du toucher, du mouvement et de l’écoute du corps, au studio ou en retraite.",
  ws_link="Nous écrire pour les prochains ateliers",
  ws_alt="Un atelier de groupe au sol, dans une salle lumineuse pleine de plantes",
  nl_h="Restons en contact", nl_p="Une infolettre par saison, rien de plus.",
  nl_label="Courriel", nl_ph="vous@exemple.com", nl_btn="S’inscrire",
  nl_soon="L’inscription sera activée à la mise en ligne du site.",
  ft_p="Massothérapie en profondeur, dans le Plateau. Un studio, deux praticiens.",
  ft_studio="Le studio", rights="Montréal",
),
"en": dict(
  title="Brave Mind Body · Massage therapy in the Plateau, Montréal",
  desc="A massage therapy studio shared by Maud Verney and Mamoun Bennani, registered massage therapists (RMPQ). Deep tissue, myofascial release, prenatal, Thai. Near Laurier metro.",
  skip="Skip to content", menu="Menu", book="Book", other="FR", other_label="Français",
  nav=[("approche","Approach"),("praticiens","Maud and Mamoun"),("soins","Treatments"),("studio","The studio"),("contact","Contact")],
  kicker="Massage therapy in the Plateau-Mont-Royal, Montréal",
  h1="Staying where the body has something to say.",
  intro="Brave is the studio Maud Verney and Mamoun Bennani share as massage therapists. Two practices, two sensibilities, one way of listening: in depth, without forcing, together with you.",
  book_maud="Book with Maud", book_mamoun="Book with Mamoun",
  where="350 boulevard Saint-Joseph E · Laurier metro",
  hero_alt="Maud massaging the upper back of a client lying on her side, in a sage-green treatment room",
  hero_tag="Maud and Mamoun at the studio",
  ap_h="What we share",
  ap_lead="We don’t always see the same clients, but we work the same way. Whether you choose Maud or Mamoun, you’ll find these four things.",
  pillars=[
    ("A non-directive approach","We don’t force change: we go through it with you. You know what we’re doing and why, so you’re part of the process."),
    ("Staying where it’s stuck","Our techniques come from deep work (deep tissue, fascia). We take the time to stay with the discomfort, at your pace, until it lets go."),
    ("Body awareness","We ask a lot of questions, not just to gather information, but to help you feel what’s happening in your body and what it’s expressing."),
    ("Between sessions","The biggest change happens outside the studio. You leave with one or two simple things to keep working on at home."),
  ],
  pp_h="Choose the person who feels right",
  pp_lead="Some people prefer to be treated by a woman, others by a man; some like a more enveloping touch, others a more direct one. The approach stays the same, and the choice is yours.",
  maud_role="Registered massage therapist (RMPQ)",
  maud_desc="Precise touch, between gentleness and depth. Maud is interested in how physical and emotional tension connect, and tailors each appointment to the person in front of her.",
  maud_tags="Therapeutic · deep tissue · myofascial release · prenatal and postnatal · relaxation · cupping · children",
  maud_alt="Portrait of Maud Verney smiling in front of plants",
  maud_site="Her site, coming soon",
  mamoun_role="Registered massage therapist (RMPQ) and trainer",
  mamoun_desc="Calm and grounded, Mamoun works in depth and links massage to movement: what the body keeps repeating, we understand, then strengthen, to step out of old patterns.",
  mamoun_tags="Deep tissue · sports · Thai and assisted stretching · trigger points · training",
  mamoun_alt="Portrait of Mamoun Bennani smiling",
  photos_label="At the studio",
  photos=[("band-maud-neck.jpg","Maud’s hands working on a client’s neck"),("band-mamoun-back.jpg","Mamoun doing deep work on a client’s back"),("band-maud-hands.jpg","Maud’s hands resting on a client’s abdomen"),("band-mamoun-stretch.jpg","Mamoun guiding a shoulder stretch")],
  sv_h="Treatments",
  sv_lead="Every session is tailored to you. Rates and availability are in each practitioner’s booking page.",
  sv_note="Insurance receipts for all massages.",
  both="Maud and Mamoun",
  services=[
    ("Deep tissue massage","both"),("Myofascial release and fascia work","both"),
    ("Therapeutic massage","both"),("Nervous system regulation","both"),
    ("Prenatal and postnatal massage","maud"),("Relaxation massage","maud"),
    ("Silicone cupping","maud"),("Massage for children, from age 6","maud"),
    ("Thai massage and assisted stretching","mamoun"),("Personal training","mamoun"),
  ],
  st_h="The studio",
  st_lead="One calm, warm room. Soft light, pale wood, nothing extra: a place to set down what you’re carrying.",
  st_alt="The treatment room at Studio 101-A: massage table, warm lamps, anatomy prints",
  facts=[("Address","Studio 101-A, 350 boulevard Saint-Joseph E, Montréal"),("Getting here","4-minute walk from Laurier metro (orange line)"),("Insurance","Receipts provided")],
  directions="Get directions",
  ws_h="Workshops",
  ws_p="Group experiences around touch, movement and listening to the body, at the studio or on retreat.",
  ws_link="Write to us about upcoming workshops",
  ws_alt="A group workshop on the floor in a bright room full of plants",
  nl_h="Stay in touch", nl_p="One newsletter per season, nothing more.",
  nl_label="Email", nl_ph="you@example.com", nl_btn="Sign up",
  nl_soon="Sign-up will be switched on when the site goes live.",
  ft_p="Deep massage therapy in the Plateau. One studio, two practitioners.",
  ft_studio="The studio", rights="Montréal",
),
}

# ---------------------------------------------------------------- page
def page(lang):
    t = T[lang]; frm = PAGES[lang]; other = "en" if lang == "fr" else "fr"
    img = lambda f: asset(frm, "img/" + f)
    who = {"both": t["both"], "maud": "Maud", "mamoun": "Mamoun"}
    nav = "".join(f'<a href="#{i}">{E(l)}</a>' for i, l in t["nav"])
    pillars = "".join(f'<div><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in t["pillars"])
    photos = "".join(f'<img src="{img(f)}" alt="{E(a)}" loading="lazy" decoding="async">' for f, a in t["photos"])
    svcs = "".join(f'<li><span class="name">{E(n)}</span><span class="who">{E(who[w])}</span></li>' for n, w in t["services"])
    facts = "".join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in t["facts"])
    alt_fr = SITE + "/"; alt_en = SITE + "/en/"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title>
<meta name="description" content="{E(t["desc"])}">
<link rel="canonical" href="{alt_fr if lang == "fr" else alt_en}">
<link rel="alternate" hreflang="fr" href="{alt_fr}"><link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="x-default" href="{alt_fr}">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}">
<meta property="og:image" content="{SITE}/img/hero-maud.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&amp;family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset(frm, "style.css")}?v={CSSV}">
<link rel="icon" type="image/png" href="{asset(frm, "favicon.png")}"><link rel="apple-touch-icon" href="{img("icon-180.png")}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"HealthAndBeautyBusiness","name":"Brave Mind Body","url":"{SITE}","telephone":"+1-438-868-2805","address":{{"@type":"PostalAddress","streetAddress":"350 boulevard Saint-Joseph E, studio 101-A","addressLocality":"Montréal","addressRegion":"QC","addressCountry":"CA"}}}}</script>
</head>
<body>
<a class="skip" href="#main">{E(t["skip"])}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="#top"><img src="{img("logo.png")}" alt="Brave Mind Body" width="88" height="44"></a>
    <nav class="nav" id="nav" aria-label="{E(t["menu"])}">{nav}</nav>
    <div class="tools">
      <a class="lang" href="{link(frm, PAGES[other])}" hreflang="{other}" lang="{other}" aria-label="{E(t["other_label"])}">{t["other"]}</a>
      <a class="btn btn-dark" href="#praticiens">{E(t["book"])}</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{E(t["menu"])}</button>
    </div>
  </div>
</header>

<main id="main">
<section class="hero" id="top">
  <img class="hero-img" src="{img("hero-maud.jpg")}" alt="{E(t["hero_alt"])}" fetchpriority="high">
  <div class="wrap">
    <div class="hero-text">
      <p class="kicker">{E(t["kicker"])}</p>
      <h1>{E(t["h1"])}</h1>
      <div class="btns">
        <a class="btn btn-cream" href="{BOOK_MAUD}">{E(t["book_maud"])}</a>
        <a class="btn btn-light" href="{BOOK_MAMOUN}">{E(t["book_mamoun"])}</a>
      </div>
      <p class="where">{E(t["where"])}</p>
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

<section class="sec" id="praticiens">
  <div class="wrap">
    <div class="intro-block"><h2 class="h2">{E(t["pp_h"])}</h2><p class="lead">{E(t["pp_lead"])}</p></div>
    <div class="people">
      <article class="person" id="maud">
        <img src="{img("maud-portrait.jpg")}" alt="{E(t["maud_alt"])}" loading="lazy">
        <div class="person-body">
          <h3>Maud Verney</h3>
          <p class="role">{E(t["maud_role"])}</p>
          <p class="desc">{E(t["maud_desc"])}</p>
          <p class="small">{E(t["maud_tags"])}</p>
          <div class="btns"><a class="btn btn-dark" href="{BOOK_MAUD}">{E(t["book_maud"])}</a><span class="small">{E(t["maud_site"])}</span></div>
        </div>
      </article>
      <article class="person" id="mamoun">
        <img src="{img("mamoun-portrait.jpg")}" alt="{E(t["mamoun_alt"])}" loading="lazy">
        <div class="person-body">
          <h3>Mamoun Bennani</h3>
          <p class="role">{E(t["mamoun_role"])}</p>
          <p class="desc">{E(t["mamoun_desc"])}</p>
          <p class="small">{E(t["mamoun_tags"])}</p>
          <div class="btns"><a class="btn btn-dark" href="{BOOK_MAMOUN}">{E(t["book_mamoun"])}</a><a href="https://www.mamounbennani.com{"/fr/" if lang == "fr" else "/"}" class="small">mamounbennani.com</a></div>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="band" aria-label="{E(t["photos_label"])}"><div class="wrap photos">{photos}</div></section>

<section class="services sec" id="soins">
  <div class="wrap">
    <div class="side"><h2 class="h2">{E(t["sv_h"])}</h2><p class="lead">{E(t["sv_lead"])}</p><p class="small">{E(t["sv_note"])}</p></div>
    <ul class="svc">{svcs}</ul>
  </div>
</section>

<section class="forest studio sec" id="studio">
  <div class="wrap">
    <img src="{img("studio-room.jpg")}" alt="{E(t["st_alt"])}" loading="lazy">
    <div class="txt">
      <h2 class="h2">{E(t["st_h"])}</h2>
      <p class="lead">{E(t["st_lead"])}</p>
      <dl class="facts">{facts}</dl>
      <div><a class="btn btn-light" href="{MAPS}">{E(t["directions"])}</a></div>
    </div>
  </div>
</section>

<section class="more sec">
  <div class="wrap">
    <div class="workshop">
      <img src="{img("workshop.jpg")}" alt="{E(t["ws_alt"])}" loading="lazy">
      <div><h2>{E(t["ws_h"])}</h2><p class="lead">{E(t["ws_p"])}</p><a href="#contact">{E(t["ws_link"])}</a></div>
    </div>
    <form class="news" id="news">
      <h2>{E(t["nl_h"])}</h2>
      <p class="lead">{E(t["nl_p"])}</p>
      <label for="nl-email">{E(t["nl_label"])}</label>
      <div class="row"><input id="nl-email" type="email" autocomplete="email" placeholder="{E(t["nl_ph"])}" required><button class="btn btn-dark" type="submit">{E(t["nl_btn"])}</button></div>
      <p class="ok" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
</main>

<footer class="foot" id="contact">
  <div class="wrap">
    <div class="foot-grid">
      <div><img class="foot-logo" src="{img("logo.png")}" alt="Brave Mind Body" width="176" height="88" loading="lazy"><p style="color:var(--bark);max-width:340px">{E(t["ft_p"])}</p></div>
      <div><h3>Maud</h3><a href="mailto:maud.kcl.verney@gmail.com">maud.kcl.verney@gmail.com</a><span class="small">{E(t["maud_site"])}</span></div>
      <div><h3>Mamoun</h3><a href="mailto:mamounbennani@gmail.com">mamounbennani@gmail.com</a><a href="https://www.mamounbennani.com{"/fr/" if lang == "fr" else "/"}">mamounbennani.com</a></div>
      <div><h3>{E(t["ft_studio"])}</h3><span>Studio 101-A</span><span>350, boul. Saint-Joseph E</span><a href="tel:+14388682805">438 868-2805</a></div>
    </div>
    <div class="foot-base"><span>© 2026 Brave Mind Body · {E(t["rights"])}</span><a href="{link(frm, PAGES[other])}" lang="{other}">{E(t["other_label"])}</a></div>
  </div>
</footer>

<script>
{{
  const b = document.querySelector('.menu-btn'), n = document.getElementById('nav');
  b.addEventListener('click', () => {{ const o = n.classList.toggle('open'); b.setAttribute('aria-expanded', o); }});
  n.addEventListener('click', e => {{ if (e.target.tagName === 'A') {{ n.classList.remove('open'); b.setAttribute('aria-expanded', false); }} }});
  const f = document.getElementById('news');
  f.addEventListener('submit', e => {{ e.preventDefault(); f.querySelector('.ok').textContent = {repr(t["nl_soon"])}; }});
}}
</script>
</body>
</html>
'''

# ---------------------------------------------------------------- build
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree("src", OUT)
for lang, path in PAGES.items():
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(page(lang))
print("built", ", ".join(PAGES.values()), "clean" if CLEAN else "preview")
