# -*- coding: utf-8 -*-
"""All the words of the Brave Mind Body site, in French and English.

Change text here, then run: python3 build.py
FAQ answers may contain simple links.
"""

SITE = "https://www.bravemindbody.com"
PHONE = "438 868-2805"
PHONE_TEL = "+14388682805"
EMAIL_MAUD = "maud.kcl.verney@gmail.com"
EMAIL_MAMOUN = "mamounbennani@gmail.com"
SITE_MAMOUN = {"fr": "https://www.mamounbennani.com/fr/", "en": "https://www.mamounbennani.com/"}
SITE_MAUD = {"fr": "https://mamounbennani-dev.github.io/maud-site/", "en": "https://mamounbennani-dev.github.io/maud-site/en/"}
MAPS = "https://www.google.com/maps/search/?api=1&query=350+boulevard+Saint-Joseph+E+Montr%C3%A9al+QC"

# GOrendezvous (online booking) — one link per practitioner, plus the whole studio
BOOK = {
    "maud": "https://www.gorendezvous.com/bookingwidget/?companyId=126434&includedProfessionalIds=4127156",
    "mamoun": "https://www.gorendezvous.com/bookingwidget/?companyId=126434&eids=150102",
    "studio": "https://www.gorendezvous.com/bookingwidget/?companyId=126434",
}

# Personal training with Mamoun: starts with a free phone consultation (Calendly)
CALENDLY = "https://calendly.com/mamounbennani/coaching-primaltraining"
TRAINING_PAGE = {"fr": "https://www.mamounbennani.com/fr/entrainement-personnel", "en": "https://www.mamounbennani.com/personal-training"}
XFIT_MAPS = "https://www.google.com/maps/search/?api=1&query=X-Fit+3863+boulevard+Saint-Laurent+Montreal+QC"

def book(who, lang, service_id=None):
    """Booking link in the visitor's language. who: "maud", "mamoun" or "studio" (first available with either).
    With service_id, it opens GOrendezvous on that exact service (and length)."""
    url = BOOK[who] + (f"&includedServiceIds={service_id}" if service_id else "")
    return url + ("&culture=fr-CA" if lang == "fr" else "")

# Each practitioner's services on GOrendezvous: (name FR, name EN, [(minutes, price, service id), ...])
MENU = {
    "maud": [
        ("Massage thérapeutique", "Therapeutic massage", [(30, 75, 783219), (60, 120, 783217), (75, 150, 783220), (90, 170, 783218)]),
        ("Tissus profonds (deep tissue)", "Deep tissue", [(30, 75, 783223), (60, 120, 783221), (90, 170, 783222)]),
        ("Massage prénatal", "Prenatal massage", [(60, 120, 783240), (90, 170, 783224)]),
    ],
    "mamoun": [
        ("Massage thérapeutique (tissus profonds)", "Therapeutic massage (deep tissue)", [(60, 115, 782031), (90, 160, 782131), (120, 210, 782128)]),
        ("Massage thaï et étirements assistés", "Thai massage and assisted stretching", [(60, 115, 782134), (90, 160, 782135)]),
    ],
}

T = {
# =============================================================== FRANÇAIS
"fr": dict(
  title="Massothérapie dans le Plateau-Mont-Royal, Montréal | Brave",
  desc="Studio de massothérapie de Maud Verney et Mamoun Bennani (RMPQ). Tissus profonds, myofascial, prénatal, thaï. Métro Laurier. Reçus d’assurance.",
  skip="Aller au contenu", menu="Menu", book="Réserver", other="EN", other_label="English",
  nav=[("approche", "Approche"), ("soins", "Soins"), ("home#reserver", "Maud et Mamoun"), ("blog", "Blogue"), ("faq", "Questions"), ("#contact", "Contact")],
  first_free="Ou le premier rendez-vous libre, avec l’un ou l’autre",
  hero2=dict(place="Plateau-Mont-Royal · Montréal", h1="Massothérapie", sub="thérapeutique, lente et en profondeur",
    line="Ici, on vient à la rencontre de vos tensions, avec intention. Démêlez les nœuds et repartez détendus.",
    note="Massothérapeutes membres RMPQ · 8 ans de pratique · reçus d’assurance",
    alt="Deux mains travaillent en profondeur la nuque d’une cliente allongée"),
  welcome=dict(
    h="Pourquoi « Brave » ?",
    paras=["Bienvenue chez Brave, votre studio de massage thérapeutique créé par Maud Verney et Mamoun Bennani, massothérapeutes. Notre nom a vu le jour au fil de nos bientôt 8 années de pratique.",
           "Cela prend du courage de changer. C’est parfois inconfortable d’évoluer, de faire face à ce qui nous tend, à ce qui nous bloque. Mais le courage, c’est d’avancer malgré la peur, avec authenticité.",
           "Ce qui est beau dans tout ça, c’est qu’on vous accompagne. Vous n’êtes plus seul pour retrouver le chemin vers le confort et la détente, encore et encore."],
    close="On fait équipe ?"),
  expertise=dict(h="Notre expertise",
    p="Maud et Mamoun ont chacun leur style, leur art bien à eux. Pourtant, vous trouverez la même expertise, celle du relâchement myofascial, en profondeur, tout en lenteur, couche après couche, pour désarmer le corps. Notre approche met l’accent sur votre vie à l’extérieur du studio, là où votre corps vit et réagit au stress."),
  duo_intro=dict(h="Deux praticiens, un seul studio",
    p="Choisissez le thérapeute avec qui vous vous sentez bien, ou bénéficiez des techniques des deux ! Plus de place avec l’un ? L’autre a certainement une place pour vous."),
  soins_label="Nos soins",
  trust=["Massothérapeutes membres RMPQ", "Reçus d’assurance", "Vous gardez le contrôle de la pression", "On prend le temps de vous écouter dès le premier rendez-vous"],
  soins_h="Nos soins", soins_lead="Des massages thérapeutiques, lents et précis, adaptés à ce que votre corps exprime.",
  training_line="Mamoun offre aussi l’entraînement personnel, chez X-Fit.",
  duo_alt="Maud étire le bras d’une cliente et Mamoun travaille l’épaule d’un client",
  prices_link="Soins et tarifs",
  why=[
    ("Deux praticiens, un seul studio", "Choisissez la personne qui vous convient, ou prenez le premier rendez-vous libre. Si l’un est complet, l’autre a peut-être une place."),
    ("Une même exigence", "Avec Maud ou avec Mamoun, vous trouvez la même approche, en profondeur et franche, tournée vers ce que vous faites entre les séances."),
    ("On vous oriente", "Si votre besoin correspond mieux au toucher ou aux spécialités de l’autre, on vous le dira franchement."),
  ],
  ch=dict(
    h="Avec qui feriez-vous un bon match ?",
    q1="Qu’est-ce qui vous amène ?",
    r=[("tension", "Des tensions qui reviennent (cou, épaules, dos)"), ("raideur", "De la raideur, un manque de mobilité"),
       ("stress", "Du stress, un sommeil léger, de la fatigue"), ("grossesse", "Une grossesse"), ("sport", "Le sport ou un travail physique")],
    q2="Vous préférez…",
    p=[("doux", "Un toucher précis, entre douceur et profondeur"), ("ferme", "Une pression ferme et ciblée"),
       ("habille", "Rester habillé pendant la séance"), ("egal", "Peu importe")],
    go="Voir notre suggestion", result="Notre suggestion", with_="avec", see="Voir le soin", either="Maud ou Mamoun",
    only_maud="Ce soin est offert par Maud.", prenatal_note="Le massage prénatal est offert uniquement par Maud, et il ne se fait pas habillée. Vous restez couverte d’un drap et seule la zone massée est découverte.", undressed_note="Ce soin est offert par Maud et ne se fait pas habillé. Vous restez couvert·e d’un drap et seule la zone massée est découverte. Pour rester habillé·e, pensez au massage thaï avec Mamoun.", first="Premier rendez-vous libre", pick="Choisissez une réponse à chaque question.",
  ),
  home="Accueil", more="En savoir plus", all_q="Toutes les questions", blog_h="Du blogue", blog_all="Tous les articles",
  ap_more="Lire notre approche", book_h="Réserver", book_note="Chaque durée ouvre directement la réservation sur GOrendezvous.",
  related="Autres soins", faq_short="Questions sur ce soin", others="Voir tous nos soins",
  soins_page=dict(slug="massotherapie", title="Nos soins de massothérapie · Plateau-Mont-Royal · Brave",
    desc="Tissus profonds, myofascial, prénatal, système nerveux et thaï. Les soins de Maud Verney et Mamoun Bennani, avec tarifs et réservation en ligne.",
    h1="Nos soins", lead="Chaque séance est faite sur mesure. Choisissez un soin pour en savoir plus, ou réservez directement avec Maud ou Mamoun plus bas."),
  kicker="Massothérapie dans le Plateau-Mont-Royal, à Montréal",
  h1="Rester là où le corps a quelque chose à dire.",
  where="350, boul. Saint-Joseph E · métro Laurier",
  hero_alt="Maud étire le bras d’une cliente allongée et Mamoun travaille l’épaule d’un client",
  intro="Brave, c’est le studio de Maud Verney et Mamoun Bennani, massothérapeutes. Notre nom dit ce qui nous rassemble, le courage de faire ce qui aide vraiment, même quand ce n’est pas le plus confortable.",

  ap_h="Ce que nous partageons",
  ap_lead="Nous n’avons pas forcément les mêmes clients, mais nous travaillons de la même façon. Que vous choisissiez Maud ou Mamoun, vous retrouverez ces quatre choses.",
  pillars=[
    ("Faire ce qui aide vraiment", "Un massage peut faire du bien une heure. Notre but, c’est que la tension ne soit pas de retour la semaine suivante."),
    ("Vous parler franchement", "Si vos habitudes recréent la tension, on vous le dit, avec respect. Une séance ne peut pas tout régler seule."),
    ("Rester où ça coince", "Nos techniques viennent du travail en profondeur. On reste avec l’inconfort, avec votre accord et à votre rythme, jusqu’à ce que ça relâche."),
    ("Vous faites partie du travail", "On vous explique ce qu’on fait et pourquoi. Vous repartez avec une ou deux choses simples à faire entre les séances."),
  ],

  pp_h="Choisissez la personne qui vous convient",
  pp_lead="Certaines personnes aiment un toucher plus enveloppant, d’autres plus direct, et certaines ont simplement une préférence pour une personnalité. Ça ne s’explique pas toujours, mais c’est essentiel. Vous voulez vous sentir bien avec votre massothérapeute. La relation de confiance se façonne un massage à la fois. Découvrez-nous selon vos critères.",
  book_with={"maud": "Réserver avec Maud", "mamoun": "Réserver avec Mamoun"},
  with_maud="Avec Maud", with_mamoun="Avec Mamoun",
  book_online="Réserver en ligne",
  her_site="Son site", his_site="Son site",
  menu_label="Choisissez votre soin. Chaque durée ouvre directement la réservation.",
  all_slots="Toutes ses disponibilités",
  book_bar="Réserver",
  receipts="Reçus d’assurance pour tous les massages. Réservation en ligne avec GOrendezvous, ou par téléphone au 438 868-2805.",
  maud=dict(
    role="Massothérapeute (RMPQ)",
    desc="La précision du toucher, entre douceur et profondeur. Spécialiste du relâchement myofascial, Maud s’intéresse au lien entre les tensions physiques et émotionnelles, et adapte chaque rendez-vous à la personne qu’elle a devant elle.",
    tags="Thérapeutique · tissus profonds · relâchement myofascial · prénatal · système nerveux · ventouses · enfants",
    prices=[("30 min", "75 $"), ("60 min", "120 $"), ("75 min", "150 $"), ("90 min", "170 $")],
    price_note="Massage thérapeutique, tissus profonds ou prénatal. Taxes incluses.",
    short="La précision du toucher, entre douceur et profondeur. Spécialiste du relâchement myofascial, elle offre aussi le massage prénatal et les ventouses.",
    alt="Portrait de Maud Verney, souriante, au studio",
  ),
  mamoun=dict(
    role="Massothérapeute (RMPQ) et entraîneur certifié (NSCA)",
    desc="Calme, posé… et un brin nerd. Mamoun lit, teste et décortique tout ce qui touche au corps, de l’anatomie aux fascias, en passant par la biomécanique, l’entraînement fonctionnel et la santé holistique. Entraîneur certifié (NSCA) et formé en ELDOA, il relie le massage au mouvement. Ce que le corps répète, on le comprend, puis on le renforce pour sortir des vieux schémas.",
    tags="Tissus profonds · sportif · système nerveux · thaï et étirements assistés · points gâchettes · entraînement fonctionnel · santé holistique",
    prices=[("60 min", "115 $"), ("90 min", "160 $"), ("120 min", "210 $")],
    price_note="Massage thérapeutique, sportif ou thaï. Taxes incluses.",
    short="Un travail ferme et en profondeur, nourri par une curiosité de nerd pour le corps. Entraînement fonctionnel, santé holistique, points gâchettes, thaï et étirements assistés.",
    alt="Portrait de Mamoun Bennani, souriant",
  ),

  photos_label="Au studio",
  photos=[("band-maud-neck-v2.jpg", "Les mains de Maud travaillent la nuque d’une cliente"), ("band-mamoun-back-v2.jpg", "Mamoun travaille le dos d’un client en profondeur"),
          ("band-maud-hands-v2.jpg", "La main de Maud relâche l’épaule d’un client"), ("band-mamoun-stretch-v2.jpg", "Mamoun guide un étirement de l’épaule")],

  sv_h="Les soins",
  sv_lead="Chaque séance est faite sur mesure. Reçus d’assurance pour tous les massages.",
  home_cards=[
    ("t-profonds", "both", "Tissus profonds, fascias et points gâchettes, pour les tensions qui s’installent et reviennent."),
    ("t-myofascial", "both", "Un travail lent sur les fascias pour retrouver de l’espace là où tout semble collé. Ventouses avec Maud."),
    ("t-prenatal", "maud", "Installée sur le côté et bien soutenue, pour une séance adaptée à votre grossesse."),
    ("t-nerveux", "both", "Un rythme lent et des pressions enveloppantes pour sortir du mode alerte."),
    ("t-thai", "mamoun", "Pressions, mobilisations et étirements guidés, tout habillé."),
  ],
  who={"both": "Maud et Mamoun", "maud": "Maud", "mamoun": "Mamoun"},
  services=[
    ("both", "Massage thérapeutique en profondeur", "Tissus profonds, fascias et points gâchettes, pour les tensions qui s’installent et reviennent."),
    ("maud", "Grossesse, détente et famille", "Massage prénatal, ventouses, et massage pour enfants dès 6 ans."),
    ("mamoun", "Étirements et mouvement", "Massage thaï et étirements assistés, pour retrouver de l’amplitude et bouger plus librement."),
  ],
  training=dict(
    who="Mamoun", h="Entraînement personnel",
    p="Force, posture et mobilité, en privé chez X-Fit (3863, boul. Saint-Laurent), un gym calme et accessible en fauteuil roulant. Forfait de 4 séances avec programme à domicile dans votre appli. À 2 ou 3, sur demande.",
    cta="Consultation gratuite", more="En savoir plus",
    menu_name="Entraînement personnel (chez X-Fit)",
    chips=[("4 × 60 min", "360 $"), ("À 2 ou 3", "Sur demande")],
    chip_note="Commence par une consultation téléphonique gratuite.",
  ),

  st_h="Un cocon de paix",
  st_lead="Notre studio, c’est aussi une part de notre offre. Un lieu chaleureux, paisible, réconfortant, mais surtout neutre. Pour que vous arriviez avec qui vous êtes, et que vous preniez place, comme si vous étiez chez vous. Aromathérapie, matelas chauffant, lumière douce, couvertures, tapis de sol. Tout ce qu’il faut pour soutenir notre écoute bienveillante.",
  st_alt="Des mains relâchent les muscles autour de l’omoplate pendant un massage",
  street="350, boul. Saint-Joseph E",
  facts=[("Adresse", "Studio 101-A, 350, boul. Saint-Joseph E, Montréal"), ("Métro", "Laurier (ligne orange), à 4 minutes à pied"),
         ("Stationnement", "Difficile dans le Plateau, le métro ou le vélo sont plus simples"), ("Entraînement", "Chez X-Fit, 3863, boul. Saint-Laurent, studio 201, accessible en fauteuil roulant (le studio de massage ne l’est pas)")],
  directions="Itinéraire",

  faq_h="Questions fréquentes",
  faq_lead="Les détails pratiques avant votre premier rendez-vous. Votre question n’est pas là ? Appelez-nous au 438 868-2805.",
  faq=[
    ("Fournissez-vous des reçus d’assurance ?",
     "Oui. Nous sommes tous les deux massothérapeutes membres du RMPQ (Réseau des massothérapeutes professionnels du Québec). Chaque massage donne droit à un reçu officiel, à envoyer à votre assureur. La couverture varie d’un régime à l’autre, alors vérifiez combien le vôtre rembourse."),
    ("Avec qui réserver ?",
     "Avec la personne qui vous attire. Nous partageons la même approche, mais chacun a son toucher et ses spécialités. Maud offre aussi le massage prénatal, les ventouses et le massage pour enfants, et Mamoun le massage thaï, les étirements assistés et l’entraînement. Vous hésitez ? Appelez-nous, on vous guidera."),
    ("Comment se passe un premier rendez-vous ?",
     "Arrivez 5 à 10 minutes d’avance. On prend d’abord quelques minutes pour parler de votre historique de santé, de ce qui se passe et de ce que vous voulez travailler. Ensuite, on adapte la séance à vous, et on vous explique ce qu’on fait au fur et à mesure."),
    ("Quelle durée choisir ?",
     "60 minutes convient bien pour une ou deux zones, comme le cou et les épaules ou le bas du dos. 90 minutes laisse le temps de travailler tout le corps, ou des tensions installées depuis longtemps."),
    ("Qu’est-ce que je porte ?",
     "Pour le massage thérapeutique, vous vous dévêtez selon votre confort et vous restez couvert·e d’un drap et seule la zone travaillée est découverte. Pour le massage thaï et les étirements assistés, vous restez habillé·e, en vêtements amples."),
    ("Où ont lieu les entraînements ?",
     "Chez X-Fit, un gym privé au 3863, boulevard Saint-Laurent, studio 201. On n’y fait que de l’entraînement privé, donc c’est calme, sans foule ni attente. Le gym est accessible en fauteuil roulant, l’entraînement est donc ouvert à tous. On commence par une <a href=\"{CALENDLY}\" target=\"_blank\" rel=\"noopener\">consultation téléphonique gratuite</a>. <a href=\"{XFIT_MAPS}\" target=\"_blank\" rel=\"noopener\">Itinéraire vers X-Fit</a>"),
    ("Combien de séances faut-il ?",
     "Ça dépend depuis quand la tension est là, et surtout de ce que vous faites entre les séances. Pour une tension chronique, on suggère souvent quelques séances rapprochées, puis un entretien. On vous le dira franchement après la première séance."),
    ("Pourquoi nous parlez-vous de ce que je fais entre les séances ?",
     "Parce qu’une séance, c’est une heure, et que le reste de la semaine compte beaucoup plus. Si vos habitudes recréent la tension, elle reviendra. On préfère vous le dire et vous donner une ou deux choses simples à faire. C’est ce que veut dire Brave."),
    ("Comment réserver ?",
     "En ligne, avec <a href=\"{BOOK_MAUD}\" target=\"_blank\" rel=\"noopener\">Maud</a> ou avec <a href=\"{BOOK_MAMOUN}\" target=\"_blank\" rel=\"noopener\">Mamoun</a> sur GOrendezvous. Vous pouvez aussi nous appeler au 438 868-2805."),
  ],

  ws_h="Ateliers",
  ws_p="Des expériences en groupe autour du toucher, du mouvement et de l’écoute du corps, au studio ou en retraite.",
  ws_link="Écrivez-nous pour les prochains ateliers",
  ws_subject="Ateliers Brave",
  ws_alt="Un atelier de groupe au sol, dans une salle lumineuse pleine de plantes",
  ct_h="Nous joindre", ct_p="Une question avant de réserver ? Écrivez à la personne de votre choix, ou appelez-nous.",
  ct_phone="Téléphone",

  ft_p="Massothérapie en profondeur dans le Plateau-Mont-Royal. Un studio, deux praticiens.",
  ft_studio="Le studio",
),

# =============================================================== ENGLISH
"en": dict(
  title="Massage therapy in the Plateau-Mont-Royal, Montréal | Brave",
  desc="Massage studio of Maud Verney and Mamoun Bennani (RMPQ). Deep tissue, myofascial release, prenatal, Thai. Near Laurier metro. Insurance receipts.",
  skip="Skip to content", menu="Menu", book="Book", other="FR", other_label="Français",
  nav=[("approche", "Approach"), ("soins", "Treatments"), ("home#reserver", "Maud and Mamoun"), ("blog", "Blog"), ("faq", "Questions"), ("#contact", "Contact")],
  first_free="Or the first available appointment, with either of us",
  hero2=dict(place="Plateau-Mont-Royal · Montréal", h1="Massage therapy", sub="therapeutic, slow and deep",
    line="Here, we meet your tension with intention. Untangle the knots and leave relaxed.",
    note="Registered massage therapists (RMPQ) · 8 years of practice · insurance receipts",
    alt="Two hands doing deep work on a client’s neck"),
  welcome=dict(
    h="Why “Brave”?",
    paras=["Welcome to Brave, a therapeutic massage studio created by Maud Verney and Mamoun Bennani, massage therapists. Our name took shape over nearly 8 years of practice.",
           "It takes courage to change. Growing can be uncomfortable. Facing what tightens us, what holds us back. But courage means moving forward despite fear, with authenticity.",
           "The beautiful part is that we’re with you. You’re no longer alone in finding your way back to comfort and ease, again and again."],
    close="Shall we team up?"),
  expertise=dict(h="Our expertise",
    p="Maud and Mamoun each have their own style, their own art. Yet you’ll find the same expertise. Myofascial release, in depth and slowly, layer after layer, to disarm the body. Our approach puts the emphasis on your life outside the studio, where your body lives and reacts to stress."),
  duo_intro=dict(h="Two practitioners, one studio",
    p="Choose the therapist you feel good with, or benefit from both of our techniques! No room with one of us? The other will surely have a spot for you."),
  soins_label="Our treatments",
  trust=["Registered massage therapists (RMPQ)", "Insurance receipts", "You stay in control of the pressure", "We take time to listen from the first appointment"],
  soins_h="Our treatments", soins_lead="Therapeutic massage, slow and precise, adapted to what your body is expressing.",
  training_line="Mamoun also offers personal training, at X-Fit.",
  duo_alt="Maud stretching a client’s arm; Mamoun working on a client’s shoulder",
  prices_link="Treatments and prices",
  why=[
    ("Two practitioners, one studio", "Choose the person who feels right, or take the first available appointment. If one of us is fully booked, the other may have a spot."),
    ("The same standard", "With Maud or with Mamoun, you get the same approach. Deep, frank, and focused on what you do between sessions."),
    ("We point you the right way", "If your needs fit the other’s touch or specialties better, we’ll tell you frankly."),
  ],
  ch=dict(
    h="Who would be your best match?",
    q1="What brings you in?",
    r=[("tension", "Tension that keeps coming back (neck, shoulders, back)"), ("raideur", "Stiffness, lack of mobility"),
       ("stress", "Stress, light sleep, fatigue"), ("grossesse", "A pregnancy"), ("sport", "Sport or physical work")],
    q2="You prefer…",
    p=[("doux", "Precise touch, between gentleness and depth"), ("ferme", "Firm, targeted pressure"),
       ("habille", "Staying dressed during the session"), ("egal", "No preference")],
    go="See our suggestion", result="Our suggestion", with_="with", see="See the treatment", either="Maud or Mamoun",
    only_maud="This treatment is offered by Maud.", prenatal_note="Prenatal massage is offered only by Maud, and it is not done clothed. You stay covered by a sheet, with only the area being worked on uncovered.", undressed_note="This treatment is offered by Maud and is not done clothed. You stay covered by a sheet, with only the area being worked on uncovered. To stay dressed, consider Thai massage with Mamoun.", first="First available appointment", pick="Choose one answer to each question.",
  ),
  home="Home", more="Learn more", all_q="All questions", blog_h="From the blog", blog_all="All articles",
  ap_more="Read our approach", book_h="Book", book_note="Each length opens the booking directly on GOrendezvous.",
  related="Other treatments", faq_short="Questions about this treatment", others="See all treatments",
  soins_page=dict(slug="massage-therapy", title="Massage therapy treatments · Plateau-Mont-Royal · Brave",
    desc="Deep tissue, myofascial, prenatal, nervous system, Thai. Treatments by Maud Verney and Mamoun Bennani, with prices and online booking.",
    h1="Our treatments", lead="Every session is tailored to you. Choose a treatment to learn more, or book directly with Maud or Mamoun below."),
  kicker="Massage therapy in the Plateau-Mont-Royal, Montréal",
  h1="Staying where the body has something to say.",
  where="350 boulevard Saint-Joseph E · Laurier metro",
  hero_alt="Maud stretching a client’s arm; Mamoun working on a client’s shoulder",
  intro="Brave is the studio of Maud Verney and Mamoun Bennani, massage therapists. Our name says what brings us together. The courage to do what really helps, even when it isn’t the most comfortable thing.",

  ap_h="What we share",
  ap_lead="We don’t always see the same clients, but we work the same way. Whether you choose Maud or Mamoun, you’ll find these four things.",
  pillars=[
    ("Doing what really helps", "A massage can feel good for an hour. Our goal is for the tension not to be back the following week."),
    ("Speaking frankly", "If your habits keep recreating the tension, we tell you, respectfully. One session can’t fix everything on its own."),
    ("Staying where it’s stuck", "Our techniques come from deep work. We stay with the discomfort, with your consent and at your pace, until it lets go."),
    ("You’re part of the work", "We explain what we’re doing and why. You leave with one or two simple things to do between sessions."),
  ],

  pp_h="Choose the person who feels right",
  pp_lead="Some people like a more enveloping touch, others a more direct one; some simply prefer one personality. It can’t always be explained, but it’s essential. You want to feel good with your massage therapist. Trust is built one massage at a time. Get to know us by your own criteria.",
  book_with={"maud": "Book with Maud", "mamoun": "Book with Mamoun"},
  with_maud="With Maud", with_mamoun="With Mamoun",
  book_online="Book online",
  her_site="Her site", his_site="His site",
  menu_label="Choose your treatment. Each length opens the booking directly.",
  all_slots="All her availability",
  book_bar="Book",
  receipts="Insurance receipts for all massages. Book online through GOrendezvous, or call 438 868-2805.",
  maud=dict(
    role="Registered massage therapist (RMPQ)",
    desc="Precise touch, between gentleness and depth. A specialist in myofascial release, Maud is interested in how physical and emotional tension connect, and tailors each appointment to the person in front of her.",
    tags="Therapeutic · deep tissue · myofascial release · prenatal · nervous system · cupping · children",
    prices=[("30 min", "$75"), ("60 min", "$120"), ("75 min", "$150"), ("90 min", "$170")],
    price_note="Therapeutic, deep tissue or prenatal massage. Taxes included.",
    short="Precise touch, between gentleness and depth. A specialist in myofascial release; prenatal massage and cupping.",
    alt="Portrait of Maud Verney smiling in the studio",
  ),
  mamoun=dict(
    role="Registered massage therapist (RMPQ) and certified trainer (NSCA)",
    desc="Calm, grounded… and a bit of a nerd. Mamoun reads, tests and takes apart everything about the body. Anatomy, fascia, biomechanics, functional training, holistic health. A certified trainer (NSCA) trained in ELDOA, he links massage to movement. What the body keeps repeating, we understand, then strengthen, to step out of old patterns.",
    tags="Deep tissue · sports · nervous system · Thai and assisted stretching · trigger points · functional training · holistic health",
    prices=[("60 min", "$115"), ("90 min", "$160"), ("120 min", "$210")],
    price_note="Therapeutic, sports or Thai massage. Taxes included.",
    short="Firm, deep work fuelled by a nerd’s curiosity about the body. Functional training, holistic health, trigger points, Thai massage and assisted stretching.",
    alt="Portrait of Mamoun Bennani smiling",
  ),

  photos_label="At the studio",
  photos=[("band-maud-neck-v2.jpg", "Maud’s hands working on a client’s neck"), ("band-mamoun-back-v2.jpg", "Mamoun doing deep work on a client’s back"),
          ("band-maud-hands-v2.jpg", "Maud’s hand releasing a client’s shoulder"), ("band-mamoun-stretch-v2.jpg", "Mamoun guiding a shoulder stretch")],

  sv_h="Treatments",
  sv_lead="Every session is tailored to you. Insurance receipts for all massages.",
  home_cards=[
    ("t-profonds", "both", "Deep tissue, fascia and trigger points, for tension that settles in and keeps coming back."),
    ("t-myofascial", "both", "Slow work on the fascia to find space where everything feels stuck. Cupping with Maud."),
    ("t-prenatal", "maud", "Side-lying and well supported, for a session adapted to your pregnancy."),
    ("t-nerveux", "both", "A slow pace and enveloping pressure to come out of alert mode."),
    ("t-thai", "mamoun", "Pressure, mobilization and guided stretches, fully clothed."),
  ],
  who={"both": "Maud and Mamoun", "maud": "Maud", "mamoun": "Mamoun"},
  services=[
    ("both", "Deep therapeutic massage", "Deep tissue, fascia and trigger points, for tension that settles in and keeps coming back."),
    ("maud", "Pregnancy, calm and family", "Prenatal massage, cupping, and massage for children from age 6."),
    ("mamoun", "Stretching and movement", "Thai massage and assisted stretching, to regain range and move more freely."),
  ],
  training=dict(
    who="Mamoun", h="Personal training",
    p="Strength, posture and mobility, in private at X-Fit (3863 boulevard Saint-Laurent), a calm gym that is wheelchair accessible. 4-session package with a home program in your own app. In groups of 2 or 3 on request.",
    cta="Free consultation", more="Learn more",
    menu_name="Personal training (at X-Fit)",
    chips=[("4 × 60 min", "$360"), ("2 or 3 people", "On request")],
    chip_note="Starts with a free phone consultation.",
  ),

  st_h="A cocoon of calm",
  st_lead="Our studio is part of what we offer. A warm, peaceful, comforting place, and above all a neutral one. So you can arrive as you are and settle in, as if you were at home. Aromatherapy, a heated table pad, soft light, blankets, floor mats. Everything we need to support the care and attention we give you.",
  st_alt="Hands releasing the muscles around the shoulder blade during a massage",
  street="350 boulevard Saint-Joseph E",
  facts=[("Address", "Studio 101-A, 350 boulevard Saint-Joseph E, Montréal"), ("Metro", "Laurier (orange line), a 4-minute walk"),
         ("Parking", "Hard to find in the Plateau. The metro or a bike is easier"), ("Training", "At X-Fit, 3863 boulevard Saint-Laurent, studio 201: wheelchair accessible (the massage studio isn’t)")],
  directions="Get directions",

  faq_h="Questions",
  faq_lead="The practical details before your first appointment. Don’t see your question? Call us at 438 868-2805.",
  faq=[
    ("Do you provide insurance receipts?",
     "Yes. We’re both registered massage therapists with the RMPQ (Réseau des massothérapeutes professionnels du Québec). Every massage comes with an official receipt to send to your insurer. Coverage varies from plan to plan, so check how much yours reimburses."),
    ("Who should I book with?",
     "With whoever you feel drawn to. We share the same approach, but each of us has our own touch and specialties. Maud also offers prenatal massage, cupping and massage for children; Mamoun offers Thai massage, assisted stretching and training. Not sure? Call us and we’ll help you choose."),
    ("What happens at a first appointment?",
     "Arrive 5 to 10 minutes early. We first take a few minutes to go over your health history, what’s going on and what you’d like to work on. Then we adapt the session to you, and explain what we’re doing as we go."),
    ("Which length should I book?",
     "60 minutes works well for one or two areas, like the neck and shoulders or the lower back. 90 minutes gives time for the whole body, or for tension that has been building for a long time."),
    ("What should I wear?",
     "For therapeutic massage, you undress to your comfort level and stay covered with a sheet. Only the area being worked on is uncovered. For Thai massage and assisted stretching, you stay dressed, so wear loose clothes."),
    ("Where does training take place?",
     "At X-Fit, a private gym at 3863 boulevard Saint-Laurent, studio 201. Only private training happens there, so it’s calm, with no crowds and no waiting. The gym is wheelchair accessible, so training is open to everyone. We start with a <a href=\"{CALENDLY}\" target=\"_blank\" rel=\"noopener\">free phone consultation</a>. <a href=\"{XFIT_MAPS}\" target=\"_blank\" rel=\"noopener\">Directions to X-Fit</a>"),
    ("How many sessions will I need?",
     "It depends on how long the tension has been there, and above all on what you do between sessions. For chronic tension, we often suggest a few sessions close together, then maintenance. We’ll tell you frankly after the first session."),
    ("Why do you talk about what I do between sessions?",
     "Because a session is one hour, and the rest of the week counts much more. If your habits keep recreating the tension, it will come back. We’d rather tell you and give you one or two simple things to do. That’s what Brave means."),
    ("How do I book?",
     "Online, with <a href=\"{BOOK_MAUD}\" target=\"_blank\" rel=\"noopener\">Maud</a> or with <a href=\"{BOOK_MAMOUN}\" target=\"_blank\" rel=\"noopener\">Mamoun</a> on GOrendezvous. You can also call us at 438 868-2805."),
  ],

  ws_h="Workshops",
  ws_p="Group experiences around touch, movement and listening to the body, at the studio or on retreat.",
  ws_link="Write to us about upcoming workshops",
  ws_subject="Brave workshops",
  ws_alt="A group workshop on the floor in a bright room full of plants",
  ct_h="Reach us", ct_p="A question before booking? Write to whichever of us you like, or give us a call.",
  ct_phone="Phone",

  ft_p="Deep massage therapy in the Plateau-Mont-Royal. One studio, two practitioners.",
  ft_studio="The studio",
),
}
