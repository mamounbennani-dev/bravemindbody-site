# -*- coding: utf-8 -*-
"""Words of the inner pages: treatments, approach, questions and blog (French and English).

Paragraphs may contain simple links. Write {link:KEY} for a link to another page of the site
(KEY is a page key such as "approche", "faq", "t-profonds" or "blog"), and {BOOK_MAUD} / {BOOK_MAMOUN}
for the booking links. A paragraph given as ("ul", [...]) becomes a bulleted list.
"""

# ====================================================================== TREATMENTS
# who: which practitioners offer it. menu: which of their GOrendezvous groups to show (index in content.MENU).
# extra: buttons that aren't in MENU, as (who, label, price, link-or-None).
TREATMENTS = [
dict(
  key="t-profonds", who=["maud", "mamoun"], menu={"maud": [1, 0], "mamoun": [0]},
  img="page-profond.jpg", img_w=1040, img_h=1300,
  fr=dict(
    slug="massage-tissus-profonds-montreal",
    nav="Tissus profonds",
    title="Massage en profondeur (deep tissue) dans le Plateau · Brave",
    desc="Massage des tissus profonds par Maud Verney et Mamoun Bennani, massothérapeutes RMPQ, près du métro Laurier. Pour les tensions qui reviennent.",
    h1="Massage en profondeur",
    lead="Pour les tensions qui s’installent et qui reviennent. On prend le temps d’aller là où ça coince, à votre rythme, et on vous explique ce qu’on fait.",
    alt="Les deux mains de Mamoun travaillent le haut du dos d’un client",
    sections=[
      ("Pour qui", [
        "Le massage des tissus profonds s’adresse aux personnes qui vivent avec des tensions qui ne partent pas. Le cou et les épaules après des journées à l’ordinateur, le bas du dos qui se raidit, les hanches qui tirent, les jambes lourdes après l’entraînement.",
        ("ul", ["Tensions chroniques au cou, aux épaules et au haut du dos", "Bas du dos et hanches raides", "Récupération après le sport ou un travail physique", "Sensation d’être « coincé » malgré les étirements"]),
      ]),
      ("Comment se passe la séance", [
        "On commence par parler de ce qui se passe, où ça fait mal, depuis quand, ce qui aggrave ou soulage. Ensuite, on travaille de façon progressive. On réchauffe les tissus, puis on va plus en profondeur, lentement, en restant sur les zones qui en ont besoin.",
        "La pression est ferme, mais jamais brusque. On communique pendant la séance. Vous pouvez nous demander d’ajuster en tout temps, et on vous dit ce qu’on sent.",
      ]),
      ("Inconfortable, pas douloureux", [
        "Un massage en profondeur peut être inconfortable, et c’est souvent là que ça bouge. Mais il y a une différence entre un inconfort qui se respire et une douleur qui vous fait vous crisper. Si vous retenez votre souffle ou que vous serrez les dents, c’est trop, et on ajuste. Nous en parlons dans {link:b-inconfort}.",
        "Il est normal de sentir une légère sensibilité pendant un jour ou deux après la séance. Bouger doucement aide.",
      ]),
      ("Ce qui fait la différence", [
        "Une séance peut relâcher beaucoup. Mais si les mêmes habitudes reviennent toute la semaine, la tension revient aussi. C’est pour ça qu’on vous propose une ou deux choses simples à faire entre les séances, comme une pause de posture, un mouvement ou un exercice de renforcement. C’est ce que nous appelons {link:approche}.",
      ]),
    ],
    faq=[
      ("Est-ce que le massage en profondeur fait mal ?", "Il peut être inconfortable par moments, mais il ne devrait jamais être une douleur qui vous fait vous crisper. Vous gardez le contrôle. Dites-nous d’ajuster et on le fait tout de suite."),
      ("Combien de séances faut-il ?", "Ça dépend de depuis quand la tension est là et de ce que vous faites entre les séances. Pour une tension chronique, on suggère souvent quelques séances rapprochées (aux 2 à 4 semaines), puis un entretien. On en parle ensemble après la première séance."),
      ("60 ou 90 minutes ?", "60 minutes pour une ou deux zones, comme le cou et les épaules. 90 minutes pour travailler tout le corps ou des tensions installées depuis longtemps."),
    ],
  ),
  en=dict(
    slug="deep-tissue-massage-montreal",
    nav="Deep tissue",
    title="Deep tissue massage in the Plateau, Montréal · Brave",
    desc="Deep tissue massage by Maud Verney and Mamoun Bennani, registered massage therapists, near Laurier metro. For tension that keeps coming back.",
    h1="Deep tissue massage",
    lead="For tension that settles in and keeps coming back. We take the time to go where it’s stuck, at your pace, and we explain what we’re doing.",
    alt="Mamoun’s hands working deep into a client’s upper back",
    sections=[
      ("Who it’s for", [
        "Deep tissue massage is for people living with tension that doesn’t go away. Neck and shoulders after long days at a computer, a lower back that stiffens, tight hips, heavy legs after training.",
        ("ul", ["Chronic tension in the neck, shoulders and upper back", "Stiff lower back and hips", "Recovery after sport or physical work", "Feeling “stuck” despite stretching"]),
      ]),
      ("How a session works", [
        "We start by talking about what’s going on. Where it hurts, for how long, what makes it worse or better. Then we work progressively. We warm the tissue up, then go deeper, slowly, staying on the areas that need it.",
        "The pressure is firm but never abrupt. We talk during the session. You can ask us to adjust at any time, and we tell you what we feel.",
      ]),
      ("Uncomfortable, not painful", [
        "Deep tissue work can be uncomfortable, and that’s often where things shift. But there’s a difference between discomfort you can breathe through and pain that makes you tense up. If you’re holding your breath or clenching your jaw, it’s too much, and we adjust. We write about it in {link:b-inconfort}.",
        "It’s normal to feel a little tender for a day or two afterwards. Gentle movement helps.",
      ]),
      ("What makes the difference", [
        "One session can release a lot. But if the same habits come back all week, so does the tension. That’s why we give you one or two simple things to do between sessions. A posture break, a movement, a strengthening exercise. It’s what we call {link:approche}.",
      ]),
    ],
    faq=[
      ("Does deep tissue massage hurt?", "It can be uncomfortable at times, but it should never be pain that makes you tense up. You stay in control. Tell us to adjust and we do it right away."),
      ("How many sessions will I need?", "It depends on how long the tension has been there and what you do between sessions. For chronic tension, we often suggest a few sessions close together (every 2 to 4 weeks), then maintenance. We talk about it together after the first session."),
      ("60 or 90 minutes?", "60 minutes for one or two areas, like the neck and shoulders. 90 minutes to work the whole body or tension that has been building for a long time."),
    ],
  ),
),
dict(
  key="t-myofascial", who=["maud", "mamoun"], menu={"maud": [0], "mamoun": [0]},
  img="page-myo.jpg", img_w=1040, img_h=1300,
  fr=dict(
    slug="relachement-myofascial-montreal",
    nav="Relâchement myofascial",
    title="Relâchement myofascial et fasciathérapie à Montréal · Brave",
    desc="Relâchement myofascial, fascias et points gâchettes avec Maud Verney et Mamoun Bennani, massothérapeutes RMPQ, dans le Plateau. Ventouses avec Maud.",
    h1="Relâchement myofascial",
    lead="Un travail lent et précis sur les fascias, ces enveloppes qui relient tout le corps. Pour retrouver de l’espace là où tout semble collé.",
    alt="Maud pose des ventouses sur le dos d’une cliente",
    sections=[
      ("Les fascias, c’est quoi ?", [
        "Les fascias sont des tissus conjonctifs qui enveloppent les muscles, les organes et les articulations, comme une toile continue d’un bout à l’autre du corps. Avec le stress, les blessures, l’immobilité ou les gestes répétitifs, cette toile peut perdre de sa souplesse. On le ressent comme une raideur diffuse, une zone « collée » ou une tension qui tire ailleurs que là où elle a commencé.",
      ]),
      ("Comment on travaille", [
        "Le relâchement myofascial se fait avec peu ou pas d’huile, avec des pressions lentes et soutenues. On attend que le tissu cède au lieu de le forcer. C’est un travail d’écoute, où le corps donne le rythme.",
        "Maud est spécialiste de cette approche (fasciathérapie et tissus profonds) et peut l’accompagner de ventouses en silicone. Mamoun l’intègre à ses massages thérapeutiques, avec le travail des points gâchettes, ces nœuds sensibles qui envoient la douleur à distance.",
      ]),
      ("Pour qui", [
        ("ul", ["Raideur qui revient malgré les étirements", "Tensions liées au stress ou à une ancienne blessure", "Cicatrices et zones « collées »", "Douleur qui semble se déplacer"]),
      ]),
      ("Et après", [
        "Le relâchement tient mieux quand on bouge. On vous montre comment garder cette nouvelle mobilité entre les séances, parce que c’est là que le changement se fait vraiment.",
      ]),
    ],
    faq=[
      ("Quelle différence avec le massage en profondeur ?", "Le massage en profondeur travaille surtout le muscle, avec une pression ferme. Le relâchement myofascial est plus lent. On travaille les enveloppes autour des muscles et on attend que le tissu se relâche. Les deux se combinent souvent dans une même séance."),
      ("Est-ce que je peux demander des ventouses ?", "Oui, avec Maud. Les ventouses en silicone créent une succion qui soulève les tissus au lieu de les comprimer. Elles peuvent laisser des marques rondes pendant quelques jours."),
    ],
  ),
  en=dict(
    slug="myofascial-release-montreal",
    nav="Myofascial release",
    title="Myofascial release and fascia work in Montréal · Brave",
    desc="Myofascial release, fascia and trigger point work with Maud Verney and Mamoun Bennani, registered massage therapists, in the Plateau. Cupping with Maud.",
    h1="Myofascial release",
    lead="Slow, precise work on the fascia, the layers that connect the whole body. To find space again where everything feels stuck together.",
    alt="Maud placing cups on a client’s back",
    sections=[
      ("What is fascia?", [
        "Fascia is connective tissue that wraps the muscles, organs and joints, like a continuous web from one end of the body to the other. With stress, injuries, stillness or repetitive movements, this web can lose its flexibility. You feel it as a diffuse stiffness, an area that feels “glued”, or tension that pulls somewhere other than where it started.",
      ]),
      ("How we work", [
        "Myofascial release uses little or no oil, with slow, sustained pressure. We wait for the tissue to let go instead of forcing it. It’s a listening kind of work. The body sets the pace.",
        "Maud specializes in this approach (fascia therapy and deep tissue) and can add silicone cupping. Mamoun brings it into his therapeutic massage, together with trigger point work. Those tender knots that send pain somewhere else.",
      ]),
      ("Who it’s for", [
        ("ul", ["Stiffness that comes back despite stretching", "Tension linked to stress or an old injury", "Scars and areas that feel “glued”", "Pain that seems to move around"]),
      ]),
      ("And afterwards", [
        "The release lasts better when you move. We show you how to keep that new mobility between sessions, because that’s where the real change happens.",
      ]),
    ],
    faq=[
      ("How is it different from deep tissue massage?", "Deep tissue mostly works the muscle, with firm pressure. Myofascial release is slower. We work the layers around the muscles and wait for the tissue to release. The two are often combined in the same session."),
      ("Can I ask for cupping?", "Yes, with Maud. Silicone cups create suction that lifts the tissue instead of compressing it. They can leave round marks for a few days."),
    ],
  ),
),
dict(
  key="t-prenatal", who=["maud"], menu={"maud": [2]},
  img="maud-portrait-v3.jpg", img_w=880, img_h=880,
  fr=dict(
    slug="massage-prenatal-montreal",
    nav="Massage prénatal",
    title="Massage prénatal dans le Plateau, Montréal · Brave",
    desc="Massage prénatal avec Maud Verney, massothérapeute RMPQ, près du métro Laurier. Sur le côté avec coussins, adapté à votre grossesse.",
    h1="Massage prénatal",
    lead="Un moment pour vous et pour ce corps qui change. Maud adapte la position, la pression et le rythme à votre grossesse.",
    alt="Portrait de Maud Verney, massothérapeute",
    sections=[
      ("Pourquoi venir", [
        "Pendant la grossesse, le corps porte plus, différemment, et souvent sans répit. Beaucoup de femmes viennent pour le bas du dos, les hanches, les jambes lourdes, ou simplement pour un moment où elles n’ont rien à gérer.",
      ]),
      ("Comment se passe la séance", [
        "Vous êtes installée sur le côté, bien soutenue par des coussins, et vous pouvez changer de position quand vous en avez besoin. La pression est enveloppante, et plus profonde là où c’est confortable et utile. Le massage ne se fait pas habillée. Vous vous dévêtez selon votre confort et restez couverte d’un drap.",
        "Avant de commencer, Maud vous demande à quel stade vous en êtes et s’il y a des particularités à connaître. Si votre grossesse est suivie de près ou considérée à risque, parlez-en d’abord à votre médecin ou à votre sage-femme.",
      ]),
      ("Avec Maud", [
        "Maud travaille avec douceur et profondeur, en écoutant ce que le corps exprime. Elle vous propose aussi des gestes simples pour soulager entre les séances. Le massage prénatal est offert en 60 ou 90 minutes.",
      ]),
    ],
    faq=[
      ("À partir de quand peut-on recevoir un massage prénatal ?", "Écrivez à Maud ou dites-lui à quel stade vous en êtes au moment de réserver. Elle vous dira ce qui est possible pour vous. En cas de grossesse à risque, demandez d’abord l’avis de votre médecin ou de votre sage-femme."),
      ("Est-ce que je serai à plat ventre ?", "Non. Vous êtes installée sur le côté, avec des coussins, et on adapte selon votre confort."),
    ],
  ),
  en=dict(
    slug="prenatal-massage-montreal",
    nav="Prenatal massage",
    title="Prenatal massage in the Plateau, Montréal · Brave",
    desc="Prenatal massage with Maud Verney, registered massage therapist, near Laurier metro. Side-lying with pillows, adapted to your pregnancy.",
    h1="Prenatal massage",
    lead="A moment for you and for a body that is changing. Maud adapts the position, pressure and pace to your pregnancy.",
    alt="Portrait of Maud Verney, massage therapist",
    sections=[
      ("Why come", [
        "During pregnancy, the body carries more, differently, and often without a break. Many women come for the lower back, the hips, heavy legs, or simply for a moment where they have nothing to manage.",
      ]),
      ("How a session works", [
        "You lie on your side, well supported by pillows, and you can change position whenever you need to. The pressure is adapted. Enveloping, and deeper where it’s comfortable and useful. The massage is not done clothed. You undress to your comfort level and stay covered by a sheet.",
        "Before starting, Maud asks how far along you are and whether there’s anything she should know. If your pregnancy is closely monitored or considered high-risk, talk to your doctor or midwife first.",
      ]),
      ("With Maud", [
        "Maud works with gentleness and depth, listening to what the body is expressing. She also shows you simple things to ease tension between sessions. Prenatal massage is offered in 60 or 90 minutes.",
      ]),
    ],
    faq=[
      ("When can I start getting prenatal massage?", "Write to Maud, or tell her how far along you are when you book. She’ll tell you what’s possible for you. If your pregnancy is high-risk, check with your doctor or midwife first."),
      ("Will I lie on my stomach?", "No. You lie on your side, with pillows, and we adapt to your comfort."),
    ],
  ),
),
dict(
  key="t-thai", who=["mamoun"], menu={"mamoun": [1]},
  img="band-mamoun-stretch-v2.jpg", img_w=1040, img_h=1300,
  fr=dict(
    slug="massage-thai-etirements-montreal",
    nav="Thaï et étirements",
    title="Massage thaï et étirements assistés à Montréal · Brave",
    desc="Massage thaï et étirements assistés avec Mamoun Bennani, massothérapeute RMPQ et entraîneur, près du métro Laurier. Vous restez habillé.",
    h1="Massage thaï et étirements assistés",
    lead="Pressions, mobilisations et étirements guidés, tout habillé. Pour retrouver de l’amplitude et bouger plus librement.",
    alt="Mamoun guide un étirement de l’épaule",
    sections=[
      ("Pour qui", [
        "Pour les personnes raides qui s’étirent sans résultat, les sportifs qui veulent récupérer et gagner en mobilité, et celles qui préfèrent rester habillées pendant leur séance.",
      ]),
      ("Comment se passe la séance", [
        "Vous portez des vêtements souples. Mamoun combine des pressions avec les mains, les avant-bras et parfois les pieds, des mobilisations articulaires et des étirements qu’il guide pour vous. Comme il est aussi entraîneur, il observe comment vous bougez et cible ce qui limite votre mouvement.",
      ]),
      ("Ce qu’on attend de vous", [
        "La souplesse gagnée en séance se perd vite si on ne l’utilise pas. Vous repartez avec un ou deux mouvements à faire chez vous pour la garder. C’est là que les résultats se construisent.",
      ]),
    ],
    faq=[
      ("Qu’est-ce que je porte ?", "Des vêtements amples et confortables qui vous permettent de bouger, comme pour un cours de yoga."),
      ("Est-ce que c’est intense ?", "Les étirements vont juste assez loin pour être efficaces, jamais jusqu’à la douleur. Mamoun ajuste selon ce que vous ressentez."),
    ],
  ),
  en=dict(
    slug="thai-massage-stretching-montreal",
    nav="Thai and stretching",
    title="Thai massage and assisted stretching in Montréal · Brave",
    desc="Thai massage and assisted stretching with Mamoun Bennani, registered massage therapist and trainer, near Laurier metro. You stay dressed.",
    h1="Thai massage and assisted stretching",
    lead="Pressure, mobilization and guided stretches, fully clothed. To regain range and move more freely.",
    alt="Mamoun guiding a shoulder stretch",
    sections=[
      ("Who it’s for", [
        "For stiff people who stretch without results, athletes who want to recover and gain mobility, and anyone who prefers to stay dressed during their session.",
      ]),
      ("How a session works", [
        "You wear soft, loose clothes. Mamoun combines pressure with his hands, forearms and sometimes feet, joint mobilization and stretches he guides for you. Because he’s also a trainer, he watches how you move and targets what limits your movement.",
      ]),
      ("What we ask of you", [
        "Flexibility gained in a session fades quickly if you don’t use it. You leave with one or two movements to do at home to keep it. That’s where results are built.",
      ]),
    ],
    faq=[
      ("What should I wear?", "Loose, comfortable clothes you can move in, like for a yoga class."),
      ("Is it intense?", "The stretches go just far enough to be effective, never into pain. Mamoun adjusts to what you feel."),
    ],
  ),
),
dict(
  key="t-nerveux", who=["maud", "mamoun"], menu={"maud": [], "mamoun": [0]},
  extra=[("maud", {"fr": "Système nerveux apaisé · 90 min", "en": "Settled nervous system · 90 min"}, {"fr": "170 $", "en": "$170"})],
  img="page-nerveux.jpg", img_w=1040, img_h=1300,
  fr=dict(
    slug="massage-systeme-nerveux-montreal",
    nav="Système nerveux",
    title="Massage pour apaiser le système nerveux · Montréal · Brave",
    desc="Un massage pour apaiser le système nerveux avec Maud Verney ou Mamoun Bennani, à un rythme lent et avec des pressions enveloppantes. Près du métro Laurier.",
    h1="Massage pour apaiser le système nerveux",
    lead="Un rythme lent, pour que le corps sorte du mode alerte. Avec Maud ou Mamoun.",
    alt="Les mains de Maud travaillent la nuque d’une cliente",
    sections=[
      ("Pour qui", [
        "Pour les périodes où tout va trop vite, avec du stress qui s’accumule, sommeil léger, mâchoire serrée, épaules remontées, impression de ne jamais vraiment décrocher.",
      ]),
      ("Comment se passe la séance", [
        "On travaille lentement, avec des pressions enveloppantes et constantes, en portant attention à la respiration. Le but n’est pas d’aller chercher chaque nœud, mais de donner au corps assez de sécurité pour qu’il relâche de lui-même. Les tensions profondes se laissent souvent travailler mieux une fois le système nerveux calmé.",
      ]),
      ("Faire ce qui aide vraiment", [
        "Un massage peut faire beaucoup pour vous aider à souffler. Mais il ne remplace pas ce qui se passe le reste de la semaine. On vous propose des pistes simples, comme la respiration ou des pauses, pour garder cet état plus longtemps. Si vous traversez une période difficile, en parler à un professionnel de la santé peut aussi faire partie du chemin.",
      ]),
    ],
    faq=[
      ("Est-ce que c’est un massage de détente ?", "Il est profondément relaxant, mais il a un but précis, aider le corps à sortir du mode alerte. La pression est enveloppante, pas forcément légère."),
    ],
  ),
  en=dict(
    slug="nervous-system-massage-montreal",
    nav="Nervous system",
    title="Massage to settle the nervous system · Montréal · Brave",
    desc="A massage to settle the nervous system with Maud Verney or Mamoun Bennani. Slow pace, enveloping pressure. In the Plateau, near Laurier metro.",
    h1="Massage to settle the nervous system",
    lead="A slow pace, so the body can come out of alert mode. With Maud or Mamoun.",
    alt="Maud’s hands working on a client’s neck",
    sections=[
      ("Who it’s for", [
        "For times when everything moves too fast. Stress building up, light sleep, a clenched jaw, raised shoulders, the feeling of never really switching off.",
      ]),
      ("How a session works", [
        "We work slowly, with enveloping, steady pressure, paying attention to your breathing. The goal isn’t to chase every knot, but to give the body enough safety to let go on its own. Deep tension often responds better once the nervous system has calmed down.",
      ]),
      ("Doing what really helps", [
        "A massage can do a lot to help you breathe again. But it doesn’t replace what happens the rest of the week. We suggest simple things, like breathing or breaks, to help you keep that state longer. If you’re going through a hard time, talking to a health professional can also be part of the way forward.",
      ]),
    ],
    faq=[
      ("Is it a relaxation massage?", "It’s deeply relaxing, but it has a clear purpose. Helping the body come out of alert mode. The pressure is enveloping, not necessarily light."),
    ],
  ),
),
]

# ====================================================================== APPROACH
APPROACH = {
"fr": dict(
  slug="approche", nav="Approche",
  title="Notre approche, le courage de faire ce qui compte · Brave",
  desc="Brave, c’est faire ce qui aide vraiment plutôt que ce qui est confortable. L’approche de Maud Verney et Mamoun Bennani, massothérapeutes.",
  kicker="Notre approche",
  h1="Faire ce qui aide vraiment, même quand ce n’est pas le plus confortable.",
  lead="C’est de là que vient le nom. Brave, c’est le point de rencontre entre nos deux pratiques. Le courage de faire ce qui compte, pour vous comme pour nous.",
  sections=[
    ("Le confort ne suffit pas", [
      "Un massage peut faire du bien pendant une heure. On aime que vous repartiez détendu, mais ce n’est pas notre but premier. Notre but, c’est que la tension ne soit pas de retour la semaine prochaine.",
      "Ça veut dire parfois rester sur une zone inconfortable, avec votre accord et à votre rythme, parce qu’on sait que c’est là que quelque chose peut changer.",
    ]),
    ("On vous dit les choses franchement", [
      "Il nous arrive de dire à un client « Si vous continuez à faire la même chose le reste de la semaine, vous allez revenir avec le même problème. » Ce n’est pas un reproche. C’est la réalité, et on préfère vous la dire plutôt que de vous laisser revenir sans que rien ne bouge.",
      "Une séance, c’est une heure. Le reste du mois, ce sont des centaines d’heures assis, debout, stressé, en mouvement ou pas. Aussi bonne que soit la séance, elle ne peut pas tout régler seule.",
    ]),
    ("Vous faites partie du travail", [
      "Notre approche est non directive. On ne vous impose rien, on vous accompagne. On vous explique ce qu’on fait, on pose beaucoup de questions, et vous repartez avec une ou deux choses à faire, comme une habitude de posture, un mouvement, un exercice de renforcement, une façon de respirer.",
      "C’est souvent là, entre les séances, que le vrai changement se fait. Nous en parlons dans {link:b-heure}.",
    ]),
    ("Ce que ça ne veut pas dire", [
      "Être francs ne veut pas dire être durs. On respecte votre rythme, vos limites et votre consentement. « Inconfortable » ne veut jamais dire une douleur qui vous fait vous crisper. Si c’est trop, on ajuste. Le courage, c’est aussi celui de dire « là, c’est assez ».",
    ]),
    ("Deux praticiens, une même exigence", [
      "Maud travaille avec douceur et profondeur, en écoutant le lien entre le physique et l’émotionnel. Mamoun relie le massage au mouvement et au renforcement. Nous n’avons pas le même toucher ni toujours les mêmes clients. Mais nous avons la même exigence, faire ce qui compte.",
    ]),
  ],
  cta_h="Prêt à faire le travail avec nous ?",
),
"en": dict(
  slug="approach", nav="Approach",
  title="Our approach, the courage to do what matters · Brave",
  desc="Brave means doing what really helps rather than what feels comfortable. The approach of massage therapists Maud Verney and Mamoun Bennani.",
  kicker="Our approach",
  h1="Doing what really helps, even when it isn’t the most comfortable thing.",
  lead="That’s where the name comes from. Brave is where our two practices meet. The courage to do what matters, for you and for us.",
  sections=[
    ("Comfort isn’t enough", [
      "A massage can feel good for an hour. We love it when you leave relaxed, but that isn’t our first goal. Our goal is for the tension not to be back next week.",
      "Sometimes that means staying on an uncomfortable area, with your consent and at your pace, because we know that’s where something can change.",
    ]),
    ("We tell you things frankly", [
      "Sometimes we tell a client, “If you keep doing the same thing the rest of the week, you’ll come back with the same problem.” It isn’t a reproach. It’s the reality, and we’d rather tell you than let you keep coming back with nothing changing.",
      "A session is one hour. The rest of the month is hundreds of hours sitting, standing, stressed, moving or not. However good the session, it can’t fix everything on its own.",
    ]),
    ("You’re part of the work", [
      "Our approach is non-directive. We don’t impose anything, we go through it with you. We explain what we’re doing, ask a lot of questions, and you leave with one or two things to do. A posture habit, a movement, a strengthening exercise, a way of breathing.",
      "That’s often where the real change happens, between sessions. We write about it in {link:b-heure}.",
    ]),
    ("What it doesn’t mean", [
      "Being frank doesn’t mean being harsh. We respect your pace, your limits and your consent. “Uncomfortable” never means pain that makes you tense up. If it’s too much, we adjust. Courage is also saying “that’s enough for now”.",
    ]),
    ("Two practitioners, the same standard", [
      "Maud works with gentleness and depth, listening to the link between body and emotion. Mamoun connects massage to movement and strength. We don’t have the same touch or always the same clients. But we hold the same standard. Doing what matters.",
    ]),
  ],
  cta_h="Ready to do the work with us?",
),
}

# ====================================================================== QUESTIONS PAGE
FAQ_PAGE = {
"fr": dict(
  slug="questions-frequentes", nav="Questions",
  title="Questions fréquentes · Massothérapie · Brave",
  desc="Reçus d’assurance, avec qui réserver, premier rendez-vous, durée, quoi porter, entraînement chez X-Fit, comment se rendre au studio près du métro Laurier.",
  h1="Questions fréquentes",
  lead="Les détails pratiques avant votre premier rendez-vous. Votre question n’est pas là ? Appelez-nous au 438 868-2805.",
),
"en": dict(
  slug="faq", nav="Questions",
  title="Questions · Massage therapy in the Plateau · Brave",
  desc="Insurance receipts, who to book with, first appointment, length, what to wear, training at X-Fit, how to get to the studio near Laurier metro.",
  h1="Questions",
  lead="The practical details before your first appointment. Don’t see your question? Call us at 438 868-2805.",
),
}

# ====================================================================== BLOG
BLOG = {
"fr": dict(slug="blogue", nav="Blogue", title="Blogue · Brave Mind Body", h1="Blogue",
           desc="Articles de Maud Verney et Mamoun Bennani sur le massage en profondeur, l’inconfort, le travail entre les séances et le choix d’un massothérapeute.",
           lead="Ce qu’on explique souvent en séance, écrit pour que vous puissiez y revenir.", read="Lire l’article", by="Par Maud et Mamoun"),
"en": dict(slug="blog", nav="Blog", title="Blog · Brave Mind Body", h1="Blog",
           desc="Articles by Maud Verney and Mamoun Bennani on deep massage, discomfort, the work between sessions and choosing a massage therapist.",
           lead="What we often explain in sessions, written down so you can come back to it.", read="Read the article", by="By Maud and Mamoun"),
}

POSTS = [
dict(
  key="b-heure", date="2026-12-11", img="post-maud-hands-v3.jpg",
  fr=dict(
    slug="une-heure-par-mois",
    title="Une heure de massage par mois. Et les autres heures ?",
    desc="Pourquoi un massage seul ne règle pas une tension qui revient, et les gestes simples qui font la différence entre les séances.",
    lead="Une séance, c’est une heure. Le reste du mois, ce sont des centaines d’heures. Voici pourquoi on vous parle autant de ce qui se passe entre les deux.",
    body=[
      ("", ["Il nous arrive souvent de voir quelqu’un arriver avec la même tension qu’il y a un mois, au même endroit. La séance l’avait soulagé. Puis la semaine a repris, avec les mêmes heures à l’ordinateur, la même façon de porter le stress dans les épaules, le même manque de mouvement. Et la tension est revenue."]),
      ("Le massage relâche, le quotidien recharge", [
        "Un massage peut relâcher une tension, redonner de la mobilité, calmer le système nerveux. Mais si rien ne change dans ce qui l’a créée, le corps retourne là où il a l’habitude d’être. Ce n’est pas un échec du massage, c’est simplement comme ça que le corps fonctionne. Il s’adapte à ce qu’on lui demande le plus souvent.",
      ]),
      ("Ce qu’on vous propose entre les séances", [
        "Pas un programme compliqué. Une ou deux choses à la fois, qui ciblent la raison de votre tension.",
        ("ul", ["Une pause de posture toutes les heures si vous travaillez assis", "Un mouvement simple pour garder la mobilité gagnée en séance", "Un exercice de renforcement, parce qu’un muscle faible se crispe pour compenser", "Une façon de respirer quand le stress monte"]),
      ]),
      ("Pourquoi on vous le dit franchement", [
        "On pourrait se contenter de vous faire du bien une heure par mois. Mais on préfère vous dire la vérité. Sans votre part du travail, on risque de revenir au même point. C’est ce qu’on appelle {link:approche}, faire ce qui aide vraiment, même quand c’est moins confortable à entendre.",
        "La bonne nouvelle, c’est que ces petites choses s’additionnent. Et que chaque séance va plus loin quand le corps n’a pas à repartir de zéro.",
      ]),
    ],
  ),
  en=dict(
    slug="one-hour-a-month",
    title="One hour of massage a month. What about the other hours?",
    desc="Why massage alone doesn’t fix tension that keeps coming back, and the simple things that make the difference between sessions.",
    lead="A session is one hour. The rest of the month is hundreds of hours. Here’s why we talk so much about what happens in between.",
    body=[
      ("", ["We often see someone come in with the same tension as a month ago, in the same place. The session had helped. Then the week started again. The same hours at the computer, the same way of carrying stress in the shoulders, the same lack of movement. And the tension came back."]),
      ("Massage releases, daily life reloads", [
        "A massage can release tension, restore mobility and calm the nervous system. But if nothing changes in what created it, the body goes back to where it usually is. That isn’t massage failing; it’s simply how the body works. It adapts to what we ask of it most often.",
      ]),
      ("What we suggest between sessions", [
        "Not a complicated program. One or two things at a time, aimed at the reason for your tension:",
        ("ul", ["A posture break every hour if you work sitting down", "A simple movement to keep the mobility gained in the session", "A strengthening exercise, because a weak muscle tightens to compensate", "A way of breathing when stress rises"]),
      ]),
      ("Why we tell you frankly", [
        "We could simply make you feel good for an hour a month. But we’d rather tell you the truth. Without your part of the work, we’re likely to end up back where we started. That’s what we call {link:approche}: doing what really helps, even when it’s less comfortable to hear.",
        "The good news is that these small things add up. And every session goes further when the body doesn’t have to start from zero.",
      ]),
    ],
  ),
),
dict(
  key="b-inconfort", date="2026-12-11", img="post-maud-neck-v2.jpg",
  fr=dict(
    slug="inconfort-ou-douleur",
    title="Inconfort ou douleur, faire la différence pendant un massage en profondeur",
    seo="Inconfort ou douleur pendant un massage en profondeur",
    desc="Pendant un massage en profondeur, un certain inconfort est normal. Voici comment le reconnaître, et quand dire que c’est trop.",
    lead="Un massage en profondeur peut être inconfortable, et c’est souvent là que ça bouge. Mais il y a une limite, et c’est vous qui la connaissez le mieux.",
    body=[
      ("L’inconfort utile", [
        "Quand on travaille une zone tendue depuis longtemps, la pression peut être intense. On sent que « ça touche quelque chose ». Cet inconfort se respire. Vous pouvez rester détendu, souffler, et vous sentez souvent la zone céder petit à petit. C’est un bon signe.",
      ]),
      ("La douleur qui ne sert à rien", [
        "Si vous retenez votre souffle, serrez les dents, crispez les poings ou les épaules, c’est trop. Le corps se protège, et un muscle qui se protège ne relâche pas. Plus de pression ne veut pas dire plus de résultats.",
        ("ul", ["Vous arrêtez de respirer normalement", "Vous contractez d’autres parties du corps", "La douleur est vive, brûlante ou électrique", "Vous comptez les secondes pour que ça finisse"]),
      ]),
      ("Dites-le, toujours", [
        "On préfère mille fois que vous disiez « c’est trop » plutôt que d’endurer en silence. Ajuster la pression n’est pas un échec, c’est ce qui permet d’aller plus loin. Le courage, ce n’est pas de tout endurer, c’est aussi de dire où est votre limite.",
      ]),
      ("Après la séance", [
        "Une légère sensibilité pendant un jour ou deux est normale, un peu comme après un entraînement. Bougez doucement. Si une douleur vive persiste, dites-le-nous à la prochaine séance, ou consultez un professionnel de la santé si elle vous inquiète.",
        "Pour en savoir plus sur nos séances, lisez la page sur le {link:t-profonds}.",
      ]),
    ],
  ),
  en=dict(
    slug="discomfort-or-pain",
    title="Discomfort or pain, telling the difference during deep tissue massage",
    seo="Discomfort or pain during deep tissue massage",
    desc="During deep tissue massage, some discomfort is normal. Here’s how to recognize it, and when to say it’s too much.",
    lead="Deep tissue massage can be uncomfortable, and that’s often where things shift. But there is a limit, and you know it best.",
    body=[
      ("Useful discomfort", [
        "When we work on an area that has been tight for a long time, the pressure can feel intense. You feel that “it’s touching something”. This discomfort can be breathed through. You can stay relaxed, breathe out, and you often feel the area let go little by little. That’s a good sign.",
      ]),
      ("Pain that doesn’t help", [
        "If you’re holding your breath, clenching your jaw, your fists or your shoulders, it’s too much. The body protects itself, and a muscle that is protecting itself doesn’t release. More pressure doesn’t mean more results.",
        ("ul", ["You stop breathing normally", "You tighten other parts of your body", "The pain is sharp, burning or electric", "You’re counting the seconds until it ends"]),
      ]),
      ("Always say it", [
        "We would much rather hear “that’s too much” than have you endure it in silence. Adjusting the pressure isn’t a failure. It’s what lets us go further. Courage isn’t enduring everything; it’s also saying where your limit is.",
      ]),
      ("After the session", [
        "Feeling a little tender for a day or two is normal, a bit like after a workout. Move gently. If sharp pain persists, tell us at your next session, or see a health professional if it worries you.",
        "To learn more about our sessions, read the page on {link:t-profonds}.",
      ]),
    ],
  ),
),
dict(
  key="b-choisir", date="2026-12-11", img="post-duo.jpg",
  fr=dict(
    slug="maud-ou-mamoun",
    title="Maud ou Mamoun, avec qui réserver ?",
    desc="Deux massothérapeutes, une même approche. Comment choisir entre Maud Verney et Mamoun Bennani au studio Brave, dans le Plateau-Mont-Royal.",
    lead="On partage le même studio et la même façon de travailler. Mais on n’a pas le même toucher. Voici comment choisir.",
    body=[
      ("Ce qui ne change pas", [
        "Avec l’un comme avec l’autre, vous trouverez la même approche. On vous écoute, on vous explique ce qu’on fait, on travaille en profondeur sans forcer, et on vous parle franchement de ce qui peut faire une différence entre les séances. Nous sommes tous les deux massothérapeutes membres du RMPQ, avec reçus d’assurance.",
      ]),
      ("Réservez avec Maud si…", [
        ("ul", ["Vous cherchez un toucher précis, entre douceur et profondeur", "Vous êtes enceinte ({link:t-prenatal})", "Vous voulez travailler les fascias ou essayer les ventouses ({link:t-myofascial})", "Vous avez besoin d’apaiser votre système nerveux ({link:t-nerveux})", "Vous préférez être traitée par une femme"]),
      ]),
      ("Réservez avec Mamoun si…", [
        ("ul", ["Vous cherchez une pression ferme et un travail ciblé sur des tensions chroniques", "Vous voulez relier le massage au mouvement et au renforcement", "Vous préférez rester habillé ({link:t-thai})", "Vous êtes sportif ou vous voulez aussi de l’entraînement personnel"]),
      ]),
      ("Vous hésitez encore ?", [
        "Appelez-nous au 438 868-2805, on vous guidera. Et si vous voulez essayer les deux, c’est aussi une bonne façon de savoir ce qui vous convient.",
      ]),
    ],
  ),
  en=dict(
    slug="maud-or-mamoun",
    title="Maud or Mamoun, who should you book with?",
    desc="Two massage therapists, one approach. How to choose between Maud Verney and Mamoun Bennani at the Brave studio in the Plateau-Mont-Royal.",
    lead="We share the same studio and the same way of working. But we don’t have the same touch. Here’s how to choose.",
    body=[
      ("What stays the same", [
        "With either of us, you’ll find the same approach. We listen, we explain what we’re doing, we work in depth without forcing, and we talk frankly about what can make a difference between sessions. We’re both registered massage therapists with the RMPQ, with insurance receipts.",
      ]),
      ("Book with Maud if…", [
        ("ul", ["You’re looking for precise touch, between gentleness and depth", "You’re pregnant ({link:t-prenatal})", "You want fascia work or to try cupping ({link:t-myofascial})", "You need to settle your nervous system ({link:t-nerveux})", "You prefer to be treated by a woman"]),
      ]),
      ("Book with Mamoun if…", [
        ("ul", ["You want firm pressure and targeted work on chronic tension", "You want to connect massage with movement and strength", "You prefer to stay dressed ({link:t-thai})", "You’re athletic or also want personal training"]),
      ]),
      ("Still not sure?", [
        "Call us at 438 868-2805 and we’ll help you choose. And if you want to try both, that’s also a good way to find what suits you.",
      ]),
    ],
  ),
),
]


# ------------------------------------------------------------------ pages by problem
# People search by what they feel ("mal de dos"), not by technique. One page per problem,
# written for the Brave studio (both therapists), in French first.
CONDITIONS = [
dict(key="c-dos", who=["maud", "mamoun"], menu={"maud": [0, 1], "mamoun": [0]},
     img="band-mamoun-back-v2.jpg", img_w=1040, img_h=1300,
     fr=dict(slug="massotherapie-mal-de-dos-montreal", nav="Mal de dos",
        title="Massothérapie pour le mal de dos, Plateau-Mont-Royal | Brave",
        desc="Mal de dos qui revient ? Massothérapie en profondeur avec Maud Verney et Mamoun Bennani (RMPQ), dans le Plateau-Mont-Royal à Montréal. Reçus d’assurance.",
        h1="Massothérapie pour le mal de dos",
        lead="Le bas du dos qui se bloque, le milieu du dos qui brûle en fin de journée, une raideur qui ne part plus le matin. On prend le temps de trouver d’où ça vient, puis on travaille en profondeur, lentement.",
        alt="Mamoun travaille le dos d’un client allongé",
        sections=[
          ("Ce que l’on voit souvent", [
            "La plupart des maux de dos qu’on reçoit au studio ne viennent pas d’un seul endroit. Le bas du dos travaille souvent pour des hanches raides, des fessiers qui ne font plus leur part, ou une respiration qui se fait toute dans le haut du corps.",
            ("ul", ["Bas du dos raide ou qui « barre » après être resté assis",
                    "Tension entre les omoplates en fin de journée",
                    "Dos qui tire après le sport, le jardinage ou un déménagement",
                    "Douleur qui revient par vagues depuis des mois"])]),
          ("Comment on travaille", [
            "On commence par vous écouter. Depuis quand, ce qui aggrave, ce qui soulage, ce que vous faites de vos journées. Puis on regarde comment vous bougez.",
            "Ensuite on travaille les tissus en profondeur, couche après couche, autour du dos mais aussi aux hanches, aux fessiers et parfois aux jambes. On reste là où c’est tendu, à votre rythme. La pression se règle avec vous, en tout temps."]),
          ("Entre les séances", [
            "Le dos change surtout dans la semaine, pas sur la table. Vous repartez avec une ou deux choses simples, un mouvement pour les hanches, une pause dans la journée, parfois un exercice de renforcement. C’est ce que nous appelons {link:approche}.",
            "Si la douleur descend dans une jambe, s’accompagne d’engourdissements ou est apparue après une chute, consultez d’abord un médecin. On travaille volontiers en complément."]),
        ],
        faq=[
          ("Combien de séances pour un mal de dos ?", "Pour un dos qui fait mal depuis longtemps, on propose souvent deux ou trois séances à deux ou trois semaines d’intervalle, puis on espace. On fait le point ensemble après la première."),
          ("Massage en profondeur ou plus doux ?", "Ça dépend de votre dos et de votre système nerveux du moment. Un dos très irrité répond parfois mieux à un travail plus enveloppant au début. On ajuste à chaque séance."),
          ("Est-ce couvert par mon assurance ?", "Nous sommes tous les deux membres de la RMPQ et remettons un reçu après chaque massage. La couverture dépend de votre régime, alors vérifiez le montant prévu pour la massothérapie."),
        ]),
     en=dict(slug="massage-back-pain-montreal", nav="Back pain",
        title="Massage therapy for back pain, Plateau-Mont-Royal | Brave",
        desc="Back pain that keeps coming back? Deep, slow massage therapy with Maud Verney and Mamoun Bennani (RMPQ) in the Plateau-Mont-Royal, Montréal. Insurance receipts.",
        h1="Massage therapy for back pain",
        lead="A lower back that locks up, a mid back that burns by the end of the day, stiffness that won’t leave in the morning. We take the time to find where it comes from, then work deep and slowly.",
        alt="Mamoun working on a client’s back",
        sections=[
          ("What we often see", [
            "Most back pain we see in the studio doesn’t come from one spot. The lower back often works for stiff hips, glutes that no longer do their share, or breathing that happens only in the upper body.",
            ("ul", ["A stiff lower back that seizes after sitting",
                    "Tension between the shoulder blades at the end of the day",
                    "A back that pulls after sport, gardening or a move",
                    "Pain that comes back in waves for months"])]),
          ("How we work", [
            "We start by listening. How long, what makes it worse, what helps, what your days look like. Then we look at how you move.",
            "Then we work the tissue in depth, layer by layer, around the back but also the hips, glutes and sometimes the legs. We stay where it’s tight, at your pace. You set the pressure with us, at any time."]),
          ("Between sessions", [
            "A back changes mostly during the week, not on the table. You leave with one or two simple things, a hip movement, a break in your day, sometimes a strengthening exercise. It’s what we call {link:approche}.",
            "If the pain travels down a leg, comes with numbness or started after a fall, see a doctor first. We’re happy to work alongside them."]),
        ],
        faq=[
          ("How many sessions for back pain?", "For a back that has hurt for a long time, we often suggest two or three sessions two or three weeks apart, then spacing them out. We’ll talk it over after the first one."),
          ("Deep or gentler massage?", "It depends on your back and on your nervous system that day. A very irritated back sometimes responds better to more enveloping work at first. We adjust every session."),
          ("Is it covered by my insurance?", "We’re both members of the RMPQ and give a receipt after every massage. Coverage depends on your plan, so check the amount set for massage therapy."),
        ])),
dict(key="c-nuque", who=["maud", "mamoun"], menu={"maud": [0, 1], "mamoun": [0]},
     img="band-maud-neck-v2.jpg", img_w=1040, img_h=1300,
     fr=dict(slug="massotherapie-nuque-epaules-montreal", nav="Nuque et épaules",
        title="Massage nuque et épaules, Plateau-Mont-Royal, Montréal | Brave",
        desc="Nuque raide, épaules remontées, tensions du travail à l’ordinateur. Massothérapie avec Maud Verney et Mamoun Bennani (RMPQ) dans le Plateau. Reçus d’assurance.",
        h1="Nuque et épaules tendues",
        lead="Les épaules qui remontent vers les oreilles, la nuque qui craque quand vous tournez la tête, une barre entre les omoplates après une journée à l’écran. C’est ce qu’on traite le plus souvent au studio.",
        alt="Les mains de Maud travaillent la nuque d’une cliente",
        sections=[
          ("D’où ça vient", [
            "La tête pèse lourd quand elle avance vers l’écran. Les muscles du cou et du haut du dos la retiennent toute la journée, souvent sans qu’on s’en rende compte. Ajoutez le stress, une respiration courte et la mâchoire serrée, et la tension s’installe.",
            ("ul", ["Travail de bureau ou à l’ordinateur portable",
                    "Téléphone tenu longtemps, tête penchée",
                    "Stress qui se loge dans les épaules",
                    "Sommeil sur le ventre ou oreiller inadapté"])]),
          ("Ce qu’on fait pendant la séance", [
            "On travaille lentement la nuque, les trapèzes, le haut du dos, l’avant des épaules et la poitrine, qui tire souvent les épaules vers l’avant. Le relâchement myofascial et le travail des points gâchettes aident là où ça coince depuis longtemps.",
            "On vérifie aussi la mâchoire et la respiration. Quand le souffle descend dans le ventre, les épaules peuvent enfin redescendre."]),
          ("Pour que ça tienne", [
            "Un bon massage relâche beaucoup, mais votre poste de travail reste le même lundi matin. On vous montre un ou deux gestes à faire dans la journée, sans matériel, et on regarde ensemble ce qui peut changer dans vos habitudes. C’est ce que nous appelons {link:approche}."]),
        ],
        faq=[
          ("60 minutes, c’est assez pour la nuque et les épaules ?", "Oui, 60 minutes suffisent pour bien travailler la nuque, les épaules et le haut du dos. Choisissez 90 minutes si d’autres zones demandent aussi de l’attention."),
          ("Vous travaillez aussi les maux de tête ?", "Souvent, oui. Beaucoup de maux de tête de tension viennent de la nuque et de la mâchoire. Voyez notre page sur {link:c-tete}."),
          ("Est-ce que ça peut faire mal ?", "Certaines zones sont sensibles, c’est normal. Mais vous gardez le contrôle de la pression, et on ajuste dès que vous le demandez."),
        ]),
     en=dict(slug="massage-neck-shoulders-montreal", nav="Neck and shoulders",
        title="Neck and shoulder massage, Plateau-Mont-Royal, Montréal | Brave",
        desc="Stiff neck, raised shoulders, tension from computer work. Massage therapy with Maud Verney and Mamoun Bennani (RMPQ) in the Plateau. Insurance receipts.",
        h1="Neck and shoulder tension",
        lead="Shoulders creeping up to your ears, a neck that cracks when you turn your head, a bar between the shoulder blades after a day at the screen. It’s what we treat most often in the studio.",
        alt="Maud’s hands working on a client’s neck",
        sections=[
          ("Where it comes from", [
            "The head gets heavy as it moves toward the screen. The neck and upper back muscles hold it all day, often without you noticing. Add stress, short breathing and a clenched jaw, and tension sets in.",
            ("ul", ["Office or laptop work",
                    "Long phone use with the head tilted down",
                    "Stress that settles in the shoulders",
                    "Sleeping on your stomach or the wrong pillow"])]),
          ("What we do in the session", [
            "We slowly work the neck, the trapezius, the upper back, the front of the shoulders and the chest, which often pulls the shoulders forward. Myofascial release and trigger point work help where it has been stuck for a long time.",
            "We also check the jaw and the breath. When breathing drops into the belly, the shoulders can finally come down."]),
          ("Making it last", [
            "A good massage releases a lot, but your desk is the same on Monday morning. We show you one or two things to do during the day, with no equipment, and look together at what can change in your habits. It’s what we call {link:approche}."]),
        ],
        faq=[
          ("Is 60 minutes enough for neck and shoulders?", "Yes, 60 minutes is enough to work the neck, shoulders and upper back well. Choose 90 minutes if other areas need attention too."),
          ("Do you also help with headaches?", "Often, yes. Many tension headaches come from the neck and jaw. See our page on {link:c-tete}."),
          ("Can it hurt?", "Some areas are tender, which is normal. But you stay in control of the pressure, and we adjust as soon as you ask."),
        ])),
dict(key="c-tete", who=["maud", "mamoun"], menu={"maud": [0], "mamoun": [0]},
     img="hero-hands-v2.jpg", img_w=1300, img_h=1625,
     fr=dict(slug="massotherapie-maux-de-tete-tension-montreal", nav="Maux de tête de tension",
        title="Massothérapie et maux de tête de tension, Montréal | Brave",
        desc="Maux de tête qui partent de la nuque ou de la mâchoire ? Massothérapie douce et en profondeur avec Maud Verney et Mamoun Bennani (RMPQ), Plateau-Mont-Royal.",
        h1="Maux de tête de tension",
        lead="Une bande qui serre autour du front, une douleur qui monte de la nuque vers l’arrière de la tête, une mâchoire crispée au réveil. Ces maux de tête-là répondent souvent bien au travail des tissus du cou, de la tête et de la mâchoire.",
        alt="Des mains posées sur la nuque d’une personne allongée",
        sections=[
          ("Quand le massage peut aider", [
            "Les maux de tête de tension viennent souvent de muscles qui restent contractés longtemps. La base du crâne, les côtés du cou, les épaules, les tempes et les muscles de la mâchoire. Le stress et le manque de sommeil les entretiennent.",
            ("ul", ["Douleur qui serre plutôt qu’elle ne pulse",
                    "Mal de tête qui empire en fin de journée de travail",
                    "Mâchoire serrée ou grincement des dents la nuit",
                    "Nuque raide en même temps que le mal de tête"])]),
          ("Comment se passe la séance", [
            "On travaille doucement d’abord, puis plus en profondeur, la nuque, la base du crâne, les épaules et le visage, en particulier les muscles qui ferment la mâchoire. Le rythme est lent, pour que le système nerveux puisse se déposer.",
            "Beaucoup de personnes sentent la tête plus légère dès la fin de la séance. Pour un soulagement qui dure, on cherche avec vous ce qui déclenche les crises."]),
          ("Quand consulter d’abord", [
            "Un mal de tête soudain et très fort, accompagné de fièvre, de troubles de la vue ou de la parole, ou apparu après un coup à la tête, demande un avis médical rapide. Les migraines diagnostiquées sont un cas à part. On peut aider à réduire les tensions autour, en accord avec votre médecin."]),
        ],
        faq=[
          ("Vous massez la mâchoire et le visage ?", "Oui, avec votre accord. Les muscles de la mâchoire sont souvent au cœur des maux de tête de tension, et on peut les travailler de l’extérieur."),
          ("À quelle fréquence venir ?", "Au début, deux séances à deux semaines d’intervalle aident à voir ce qui change. Ensuite, une fois par mois suffit souvent comme entretien."),
          ("Quelle durée choisir ?", "60 minutes pour la nuque, la tête et les épaules. 90 minutes si le dos est aussi très tendu."),
        ]),
     en=dict(slug="massage-tension-headaches-montreal", nav="Tension headaches",
        title="Massage therapy for tension headaches, Montréal | Brave",
        desc="Headaches that start in the neck or jaw? Gentle and deep massage therapy with Maud Verney and Mamoun Bennani (RMPQ), Plateau-Mont-Royal, Montréal.",
        h1="Tension headaches",
        lead="A band squeezing around the forehead, pain rising from the neck to the back of the head, a clenched jaw on waking. These headaches often respond well to work on the tissues of the neck, head and jaw.",
        alt="Hands resting on the neck of a person lying down",
        sections=[
          ("When massage can help", [
            "Tension headaches often come from muscles that stay contracted for a long time. The base of the skull, the sides of the neck, the shoulders, the temples and the jaw muscles. Stress and lack of sleep keep them going.",
            ("ul", ["Pain that squeezes rather than throbs",
                    "A headache that gets worse at the end of a workday",
                    "A clenched jaw or grinding at night",
                    "A stiff neck at the same time as the headache"])]),
          ("How a session works", [
            "We work gently first, then deeper, on the neck, the base of the skull, the shoulders and the face, especially the muscles that close the jaw. The pace is slow, so the nervous system can settle.",
            "Many people feel their head lighter by the end of the session. For relief that lasts, we look with you at what triggers the headaches."]),
          ("When to see a doctor first", [
            "A sudden, very strong headache with fever, vision or speech problems, or one that started after a blow to the head needs quick medical advice. Diagnosed migraines are a separate case. We can help reduce the tension around them, in agreement with your doctor."]),
        ],
        faq=[
          ("Do you massage the jaw and face?", "Yes, with your consent. The jaw muscles are often at the heart of tension headaches, and we can work them from the outside."),
          ("How often should I come?", "At first, two sessions two weeks apart help show what changes. After that, once a month is often enough to maintain."),
          ("Which length should I choose?", "60 minutes for the neck, head and shoulders. 90 minutes if your back is also very tight."),
        ])),
dict(key="c-chronique", who=["maud", "mamoun"], menu={"maud": [0, 1], "mamoun": [0]},
     img="band-maud-hands-v2.jpg", img_w=1040, img_h=1300,
     fr=dict(slug="massotherapie-douleur-chronique-montreal", nav="Douleur chronique",
        title="Massothérapie et douleur chronique, Plateau-Mont-Royal | Brave",
        desc="Une douleur qui dure depuis des mois ou des années ? Massothérapie lente, à l’écoute et en profondeur avec Maud Verney et Mamoun Bennani (RMPQ), à Montréal.",
        h1="Vivre avec une douleur chronique",
        lead="Quand une douleur dure depuis des mois, elle ne se loge plus seulement dans un muscle. Elle fatigue, elle inquiète, elle change la façon de bouger et de dormir. On travaille avec tout ça, lentement, sans forcer.",
        alt="Les mains de Maud posées sur le dos d’une cliente",
        sections=[
          ("Ce que nous savons de la douleur qui dure", [
            "Avec le temps, le corps apprend à se protéger. Les muscles restent sur leurs gardes, le système nerveux devient plus sensible, et des zones qui n’étaient pas touchées au départ finissent par tirer aussi. Ce n’est pas « dans votre tête ». C’est un corps qui s’est adapté.",
            "C’est pour ça qu’on ne cherche pas seulement à « défaire un nœud ». On cherche à redonner au corps un sentiment de sécurité, pour qu’il puisse relâcher."]),
          ("Comment on vous accompagne", [
            "La première séance commence par une vraie discussion. Votre histoire, ce qui a été essayé, ce qui aide un peu, ce qui empire. On respecte vos limites, et on ne va jamais plus loin que ce que votre corps accepte ce jour-là.",
            ("ul", ["Un toucher qui part du plus doux et va en profondeur seulement si c’est utile",
                    "Du temps sur les zones voisines, pas seulement là où ça fait mal",
                    "Une attention au système nerveux et à la respiration",
                    "Une ou deux pistes simples à essayer entre les séances"])]),
          ("Un travail d’équipe", [
            "La douleur chronique se travaille rarement seul. On collabore volontiers avec votre médecin, physiothérapeute ou psychologue. Notre rôle est d’offrir un espace où votre corps peut se détendre et où vous repartez avec un peu plus de marge, séance après séance. C’est ce que nous appelons {link:approche}."]),
        ],
        faq=[
          ("Et si le massage me fait mal ?", "On commence doucement et vous gardez le contrôle en tout temps. Avec une douleur chronique, le but n’est jamais de « passer à travers » la douleur, mais de rester dans ce que votre corps accepte."),
          ("Faut-il une prescription ?", "Non. Certaines assurances en demandent une pour rembourser, vérifiez votre régime. Nous remettons un reçu RMPQ après chaque massage."),
          ("Maud ou Mamoun ?", "Les deux reçoivent des personnes qui vivent avec une douleur chronique. Maud travaille beaucoup à partir de l’écoute et du système nerveux, Mamoun relie le travail manuel au mouvement et au renforcement. Le questionnaire de la page {link:soins} peut vous aider à choisir."),
        ]),
     en=dict(slug="massage-chronic-pain-montreal", nav="Chronic pain",
        title="Massage therapy and chronic pain, Plateau-Mont-Royal | Brave",
        desc="Pain that has lasted for months or years? Slow, attentive and deep massage therapy with Maud Verney and Mamoun Bennani (RMPQ), in Montréal.",
        h1="Living with chronic pain",
        lead="When pain has lasted for months, it no longer sits in just one muscle. It tires you, worries you, changes how you move and sleep. We work with all of that, slowly, without forcing.",
        alt="Maud’s hands resting on a client’s back",
        sections=[
          ("What we know about pain that lasts", [
            "Over time, the body learns to protect itself. Muscles stay on guard, the nervous system becomes more sensitive, and areas that weren’t involved at first start to pull too. It isn’t “in your head”. It’s a body that has adapted.",
            "That’s why we don’t only try to “undo a knot”. We try to give the body a sense of safety again, so it can let go."]),
          ("How we support you", [
            "The first session starts with a real conversation. Your story, what has been tried, what helps a little, what makes it worse. We respect your limits and never go further than what your body accepts that day.",
            ("ul", ["Touch that starts gently and goes deep only when useful",
                    "Time on the surrounding areas, not only where it hurts",
                    "Attention to the nervous system and the breath",
                    "One or two simple things to try between sessions"])]),
          ("Teamwork", [
            "Chronic pain is rarely worked on alone. We’re happy to collaborate with your doctor, physiotherapist or psychologist. Our role is to offer a space where your body can relax and where you leave with a little more room, session after session. It’s what we call {link:approche}."]),
        ],
        faq=[
          ("What if the massage hurts?", "We start gently and you stay in control at all times. With chronic pain, the goal is never to “push through” pain, but to stay within what your body accepts."),
          ("Do I need a prescription?", "No. Some insurers require one to reimburse, so check your plan. We give an RMPQ receipt after every massage."),
          ("Maud or Mamoun?", "Both see people living with chronic pain. Maud works a lot from listening and the nervous system, Mamoun connects hands-on work with movement and strength. The questionnaire on our {link:soins} page can help you choose."),
        ])),
]


# ------------------------------------------------------------------ privacy (Québec Law 25)
PRIVACY = {
"fr": dict(
  slug="confidentialite", nav="Confidentialité",
  title="Politique de confidentialité · Brave Mind Body",
  desc="Comment Maud Verney et Mamoun Bennani, massothérapeutes au studio Brave à Montréal, recueillent, utilisent et protègent vos renseignements personnels.",
  h1="Politique de confidentialité", updated="Dernière mise à jour, décembre 2026",
  sections=[
    ("Qui est responsable", "<p>Maud Verney et Mamoun Bennani, massothérapeutes membres du RMPQ, sont responsables de la protection de vos renseignements personnels au studio Brave. Pour nous joindre, écrivez à <a href=\"mailto:maud.kcl.verney@gmail.com\">maud.kcl.verney@gmail.com</a> ou à <a href=\"mailto:mamounbennani@gmail.com\">mamounbennani@gmail.com</a>, ou appelez au <a href=\"tel:+14388682805\">438 868-2805</a>.</p>"),
    ("Ce que nous recueillons et pourquoi", "<ul><li><b>Prise de rendez-vous.</b> Votre nom, vos coordonnées et l’heure de vos rendez-vous, recueillis par GOrendezvous pour réserver vos séances et vous les rappeler. Pour une consultation d’entraînement avec Mamoun, Calendly recueille les mêmes informations.</li><li><b>Renseignements de santé.</b> Ce que vous nous indiquez dans le formulaire de réservation ou pendant une séance (motif de consultation, blessures, conditions). Ils servent uniquement à vous offrir des soins sécuritaires et à tenir votre dossier client, comme l’exige la massothérapie. Les reçus d’assurance ne contiennent que ce que votre assureur demande.</li><li><b>Visites du site.</b> Un simple compteur des pages vues et des clics sur les boutons de réservation, sans témoins (cookies) et sans données qui vous identifient.</li></ul>"),
    ("Qui y a accès", "<p>Maud et Mamoun seulement. Le studio utilise un même compte GOrendezvous, donc votre dossier peut être consulté par l’un ou l’autre, par exemple si vous réservez avec les deux. Vos renseignements ne sont jamais vendus ni partagés à des fins publicitaires. Ils sont hébergés par les services que nous utilisons (GOrendezvous, Calendly, Google, Cloudflare), dont certains peuvent les conserver à l’extérieur du Québec.</p>"),
    ("Combien de temps", "<p>Les dossiers clients sont conservés pendant la durée exigée par les obligations professionnelles et fiscales, puis détruits. Les statistiques du site sont conservées uniquement sous forme de statistiques.</p>"),
    ("Vos droits", "<p>Vous pouvez demander à consulter, corriger ou supprimer vos renseignements, ou retirer votre consentement, en nous écrivant à l’une des adresses ci-dessus. Nous vous répondrons dans un délai de 30 jours.</p>"),
  ],
),
"en": dict(
  slug="privacy", nav="Privacy",
  title="Privacy policy · Brave Mind Body",
  desc="How Maud Verney and Mamoun Bennani, massage therapists at the Brave studio in Montréal, collect, use and protect your personal information.",
  h1="Privacy policy", updated="Last updated December 2026",
  sections=[
    ("Who is responsible", "<p>Maud Verney and Mamoun Bennani, registered massage therapists (RMPQ), are responsible for protecting your personal information at the Brave studio. To reach us, write to <a href=\"mailto:maud.kcl.verney@gmail.com\">maud.kcl.verney@gmail.com</a> or <a href=\"mailto:mamounbennani@gmail.com\">mamounbennani@gmail.com</a>, or call <a href=\"tel:+14388682805\">438 868-2805</a>.</p>"),
    ("What we collect and why", "<ul><li><b>Booking.</b> Your name, contact details and appointment times, collected by GOrendezvous to book your sessions and remind you of them. For a training consultation with Mamoun, Calendly collects the same information.</li><li><b>Health information.</b> What you tell us in the booking form or during a session (reason for your visit, injuries, conditions). It is used only to give you safe care and keep your client file, as massage therapy requires. Insurance receipts contain only what your insurer asks for.</li><li><b>Website visits.</b> A simple count of page views and clicks on the booking buttons, with no cookies and no data that identifies you.</li></ul>"),
    ("Who can see it", "<p>Only Maud and Mamoun. The studio uses one shared GOrendezvous account, so your file can be seen by either of us, for example if you book with both. Your information is never sold or shared for advertising. It is held by the services we use (GOrendezvous, Calendly, Google, Cloudflare), some of which may store it outside Québec.</p>"),
    ("How long", "<p>Client files are kept for the period required by professional and tax obligations, then destroyed. Website statistics are kept as statistics only.</p>"),
    ("Your rights", "<p>You can ask to see, correct or delete your information, or withdraw your consent, by writing to either address above. We will reply within 30 days.</p>"),
  ],
),
}
