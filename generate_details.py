#!/usr/bin/env python3
"""Génère les pages détail (news + programmes) à partir d'un template unique."""
import os

TEMPLATE = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · INJAZ Al Maghrib</title>
<meta name="description" content="{meta}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Roboto:wght@400;500;700&family=Dancing+Script:wght@600;700&family=Noto+Kufi+Arabic:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
</head>
<body>
<!--#include virtual="/partials/header.html" -->
<script>var n=document.querySelector('[data-page="{nav}"]'); if(n) n.classList.add("active");</script>

<section class="page-header">
  <div class="container">
    <span class="eyebrow-yellow">{eyebrow}</span>
    <h1>{title}</h1>
    <p>{lead}</p>
    <nav class="breadcrumb"><a href="/">Accueil</a> · <a href="/{back}.html">{back_label}</a> · {short}</nav>
  </div>
</section>

<section class="content-page">
  <div class="container content-grid">
    <article class="content-main">
      <div class="duotone-green" style="border-radius: var(--radius); overflow:hidden; margin-bottom: var(--s-6); aspect-ratio: 16/9;">
        <img src="{image}" alt="{title}">
      </div>
{body}
    </article>

    <aside class="content-side">
      <h4>{side_title}</h4>
      <ul>
{side_links}
      </ul>
      <h4 style="margin-top: 32px;">Partager</h4>
      <div style="display:flex; gap:8px; margin-top:8px; flex-wrap:wrap;">
        <a href="#" class="btn btn-secondary" style="padding:8px 14px; font-size:0.85rem;">Facebook</a>
        <a href="#" class="btn btn-secondary" style="padding:8px 14px; font-size:0.85rem;">LinkedIn</a>
        <a href="#" class="btn btn-secondary" style="padding:8px 14px; font-size:0.85rem;">X</a>
      </div>
    </aside>
  </div>
</section>

<!--#include virtual="/partials/footer.html" -->
</body>
</html>
"""

NEWS = [
    {"slug":"company-program-finale-2025","title":"La finale nationale du Company Program révèle 23 junior-entreprises","eyebrow":"COMPETITION · 15 MAI 2026","lead":"Trois jours de pitchs devant un jury composé de chefs d'entreprise et d'investisseurs.","image":"/img/15-ans-injaz.jpg","body":[
        "Le Company Program est notre programme phare en lycée : créer une véritable mini-entreprise sur une année scolaire. La finale nationale 2025 a rassemblé les meilleures équipes du Royaume, sélectionnées à l'issue des compétitions régionales.",
        "Vingt-trois junior-entreprises ont défendu leurs projets devant un jury composé de chefs d'entreprise, d'investisseurs et de représentants institutionnels. Au programme : pitch business, démonstration produit, échange sur le modèle économique et perspectives de croissance.",
        "Cette édition s'est distinguée par la diversité des secteurs représentés : agritech, économie circulaire, services à la personne, artisanat moderne, applications mobiles éducatives. Les équipes lauréates représenteront le Maroc lors de la prochaine Youth Entrepreneurship Celebration régionale.",
        "Au-delà du palmarès, le Company Program transforme durablement les élèves : prise d'initiative, travail en équipe sous pression, gestion d'un budget réel, confrontation au marché. Des compétences qui les accompagneront bien au-delà de leurs études."
    ]},
    {"slug":"assemblee-generale-2026","title":"Assemblée générale ordinaire : feuille de route 2026-2028 adoptée","eyebrow":"COMMUNIQUE · 2 MAI 2026","lead":"Cap sur 100 000 nouveaux jeunes accompagnés d'ici fin 2028, avec un effort particulier en milieu rural.","image":"/img/Assemblee-generale.jpeg","body":[
        "Réunie en assemblée générale ordinaire, la gouvernance d'INJAZ Al Maghrib a adopté à l'unanimité la feuille de route triennale 2026-2028. Cette feuille de route fixe trois priorités stratégiques pour les trois prochaines années.",
        "Première priorité : élargir significativement notre empreinte territoriale, avec un objectif de 100 000 jeunes additionnels accompagnés d'ici fin 2028. Un effort particulier sera porté sur les zones rurales et les provinces du Sud.",
        "Deuxième priorité : approfondir l'intégration de nos programmes dans le cursus scolaire public, en lien étroit avec le Ministère et les académies régionales d'éducation et de formation.",
        "Troisième priorité : renforcer notre incubateur INJAZ Factory et son écosystème post-incubation, pour mieux accompagner les jeunes porteurs de projet jusqu'à la rentabilité de leur entreprise."
    ]},
    {"slug":"yec-caire-2025","title":"Les juniors marocains à la Youth Entrepreneurship Celebration du Caire","eyebrow":"INTERNATIONAL · 18 AVRIL 2026","lead":"Deux équipes du Royaume distinguées parmi les meilleures délégations de la région MENA.","image":"/img/injaz-rapport.jpg","body":[
        "La Youth Entrepreneurship Celebration (YEC) est le grand rendez-vous régional du réseau INJAZ. Chaque année, les meilleures junior-entreprises de chaque pays membre se retrouvent pour une compétition régionale.",
        "L'édition 2025 s'est tenue au Caire et a rassemblé des délégations de 15 pays. Le Maroc y était représenté par les équipes lauréates de notre finale nationale. Deux d'entre elles sont reparties avec un prix régional.",
        "Au-delà du palmarès, ces compétitions internationales offrent à nos jeunes une expérience formatrice unique : confrontation à d'autres cultures entrepreneuriales, networking avec des mentors régionaux, ouverture sur des marchés export potentiels.",
        "Nous remercions chaleureusement les enseignants, bénévoles et partenaires qui ont accompagné ces équipes tout au long de l'année."
    ]},
    {"slug":"factory-oujda-printemps","title":"Lancement d'une nouvelle session d'INJAZ Factory à Oujda","eyebrow":"PROGRAMME · 3 AVRIL 2026","lead":"Vingt porteurs de projet sélectionnés pour la promotion de printemps, dans un pôle régional dédié.","image":"/img/BANNDT217.png","body":[
        "Notre incubateur INJAZ Factory s'étend à l'Oriental avec l'ouverture officielle d'un pôle régional à Oujda. La promotion de printemps accueille vingt porteurs de projet sélectionnés sur dossier et entretien, parmi plus de 200 candidatures reçues.",
        "Les profils sont diversifiés : diplômés récents, jeunes entrepreneurs déjà lancés en quête d'accompagnement, étudiants en dernière année avec un projet déjà mature.",
        "Tous bénéficieront du parcours INJAZ Factory : bootcamp d'idéation, mentorat individuel avec un cadre senior, ateliers techniques (juridique, fiscal, financier, commercial) et Demo Day final devant un jury d'investisseurs.",
        "L'ouverture du pôle d'Oujda répond à une demande forte du tissu économique local et à notre volonté de mieux servir les régions historiquement moins accompagnées. Bonne route à cette nouvelle promotion."
    ]},
    {"slug":"partenariat-secteur-agricole","title":"Signature d'un protocole d'accord avec un acteur majeur du secteur agricole","eyebrow":"PARTENARIAT · 22 MARS 2026","lead":"Un programme dédié aux jeunes ruraux verra le jour à la rentrée 2026 dans trois régions pilotes.","image":"/img/WhatsApp-Image-2025-11-13-at-14.23.12.jpeg","body":[
        "INJAZ Al Maghrib et un acteur majeur du secteur agricole marocain ont signé un protocole d'accord triennal qui donnera naissance, dès la rentrée 2026, à un programme dédié aux jeunes ruraux dans trois régions pilotes.",
        "Ce programme combinera modules d'éducation à l'entrepreneuriat adaptés au contexte rural, sessions de littératie financière, et mise en relation avec des coopératives et structures de financement locales.",
        "Trois régions pilotes ont été retenues pour 2026-2027, sur la base de critères démographiques et économiques : densité de jeunes en activité agricole, dynamisme des coopératives existantes, présence d'acteurs bancaires partenaires.",
        "Ce partenariat illustre notre conviction : l'entrepreneuriat ne se résume pas à la création de start-up urbaines. C'est aussi une voie d'émancipation pour les jeunes des territoires."
    ]},
    {"slug":"portraits-benevoles","title":"Portraits : trois bénévoles racontent ce que leur a appris l'animation en classe","eyebrow":"REPORTAGE · 14 MARS 2026","lead":"Trois profils, trois métiers, une même conviction sur la transmission.","image":"/img/White-and-Black-Simple-Marketing-LinkedIn-Banner.png","body":[
        "Le bénévolat est au cœur du modèle INJAZ. Sans les milliers de cadres d'entreprise qui prennent quelques heures sur leur temps professionnel pour animer une session en classe, rien ne serait possible. Ce mois-ci, nous donnons la parole à trois d'entre eux.",
        "Karim travaille dans le secteur bancaire à Casablanca. Bénévole depuis quatre ans, il anime principalement le module Be a Banker dans des lycées du grand Casablanca. Il dit y trouver autant qu'il y apporte : les questions des élèves obligent à reformuler des évidences professionnelles.",
        "Sanaa est cheffe de projet dans une entreprise industrielle de Tanger. Elle accompagne des équipes du Company Program. Pour elle, voir une équipe de seize ans présenter un business model qu'elles ont elles-mêmes construit est un moment qui marque.",
        "Youssef est consultant indépendant. Il intervient sur le module Job Shadow Day. Ce qu'il préfère, c'est quand un élève lui dit à la fin : je pensais que ça consistait à ça, mais en fait c'est tout autre chose. Ce moment-là, c'est tout l'intérêt du programme."
    ]},
    {"slug":"innovation-camp-mobilite","title":"Innovation Camp universitaire : 24 heures pour repenser la mobilité urbaine","eyebrow":"EVENEMENT · 28 FEVRIER 2026","lead":"Cent étudiants, six équipes finalistes, un défi soumis par une grande entreprise du transport.","image":"/img/Capture-decran-2025-11-19-093723.png","body":[
        "Le format Innovation Camp d'INJAZ Academy est devenu un rendez-vous attendu de l'année universitaire. Le principe : 24 heures, un défi réel soumis par une entreprise partenaire, et des équipes mixtes d'étudiants venus de différentes filières.",
        "L'édition de février 2026 a réuni une centaine d'étudiants autour d'un défi soumis par une grande entreprise du secteur du transport : repenser la mobilité urbaine pour les jeunes actifs, en intégrant les contraintes économiques, environnementales et sociales spécifiques aux grandes villes marocaines.",
        "Six équipes finalistes ont présenté leurs prototypes devant un jury mixte composé de cadres de l'entreprise-mécène, d'enseignants-chercheurs et d'experts du secteur.",
        "Les meilleures équipes bénéficieront d'un accompagnement post-événement pour transformer leur prototype en projet viable, avec l'appui de l'incubateur INJAZ Factory si le projet le justifie."
    ]},
    {"slug":"rapport-impact-2025","title":"Rapport d'impact 2025 : les chiffres et ce qu'ils disent vraiment","eyebrow":"BILAN · 10 FEVRIER 2026","lead":"Au-delà des indicateurs, une analyse qualitative menée avec un cabinet d'évaluation indépendant.","image":"/img/WhatsApp-Image-2022-11-03-at-10.26.29-e1667946048962.jpeg","body":[
        "Chaque année, nous publions un rapport d'impact qui dépasse les chiffres bruts pour analyser ce que nos programmes changent réellement pour les jeunes accompagnés. L'édition 2025, désormais en ligne, est le fruit d'un travail conjoint avec un cabinet d'évaluation indépendant.",
        "Côté indicateurs quantitatifs, la barre des 250 000 jeunes accompagnés depuis 2007 est franchie. Sur la seule année écoulée, plus de 32 000 jeunes ont participé à au moins un de nos programmes, encadrés par environ 3 200 bénévoles actifs.",
        "Mais le rapport va plus loin : il s'intéresse au devenir des anciens participants, trois et cinq ans après leur passage. Les résultats sont encourageants : taux d'insertion professionnelle élevé, sentiment de confiance en soi renforcé, ouverture à l'initiative entrepreneuriale plus marquée.",
        "Le rapport identifie aussi des pistes d'amélioration : mieux suivre les jeunes filles dans les programmes scientifiques, renforcer la dimension littératie financière dans les modules courts, mieux articuler nos programmes universitaires avec les services d'orientation."
    ]},
    {"slug":"reunion-alumni-2026","title":"Réunion annuelle des anciens : 400 alumni rassemblés à Casablanca","eyebrow":"ALUMNI · 20 JANVIER 2026","lead":"Témoignages, panels et mise en réseau pour la communauté grandissante des anciens d'INJAZ.","image":"/img/injaz-team2.jpg","body":[
        "La communauté des anciens participants à nos programmes est devenue, au fil des années, un actif précieux de l'association. Pour la troisième année consécutive, nous avons organisé à Casablanca la grande réunion annuelle des alumni, qui a rassemblé environ 400 personnes.",
        "Au programme : panels thématiques (entrepreneuriat, carrière internationale, économie sociale et solidaire), témoignages d'anciens devenus entrepreneurs, cadres ou enseignants, et de larges plages de networking informel.",
        "L'objectif de cette réunion va au-delà de la nostalgie. Il s'agit de consolider une communauté qui s'entraide, partage des opportunités, et qui peut à son tour s'investir bénévolement auprès des nouvelles promotions.",
        "La prochaine édition se tiendra à Marrakech, avec un format élargi sur deux jours et l'ouverture aux alumni des pays voisins du réseau JA Worldwide."
    ]},
]

PROGRAMMES = [
    {"slug":"company-program","title":"Company Program","eyebrow":"LYCEE · 16-18 ANS · 6 MOIS","lead":"Le programme emblématique d'INJAZ : créer une véritable mini-entreprise sur une année scolaire.","image":"/img/15-ans-injaz.jpg","body":[
        "Le Company Program est notre programme phare. Pendant une année scolaire, une équipe de quinze à vingt lycéens crée, gère et liquide une véritable mini-entreprise.",
        "Élection d'un bureau, vente d'actions à des proches, étude de marché, production, vente, comptabilité, dissolution finale et redistribution des bénéfices : toutes les étapes d'une entreprise réelle sont vécues.",
        "Chaque équipe est encadrée par un enseignant volontaire et par un cadre bénévole d'entreprise, qui apporte son expérience du monde professionnel. Les équipes se retrouvent ensuite lors des compétitions régionales, puis nationales.",
        "Au-delà de la création d'entreprise, ce programme transforme durablement les élèves. Confrontation au marché, gestion de l'échec, prise de décision en équipe, présentation publique : autant de compétences qui accompagnent les jeunes bien après la fin du programme."
    ]},
    {"slug":"its-my-business","title":"It's My Business","eyebrow":"COLLEGE · 13-15 ANS · 6-8 SEANCES","lead":"Premier contact des collégiens avec l'idée d'entreprise : produit, prix, client.","image":"/img/injaz-AF.jpg","body":[
        "It's My Business est notre porte d'entrée pour les collégiens. Sur six à huit séances, animées en classe par un bénévole d'entreprise, les élèves découvrent les notions de base de l'entrepreneuriat.",
        "L'approche est très concrète : études de cas locales, jeux de rôle, mini-projets en équipe. L'objectif n'est pas de former des chefs d'entreprise à 14 ans, mais de planter la graine de l'initiative et de l'ouverture sur le monde économique.",
        "Le programme est aligné avec les compétences transversales du parcours d'orientation des collégiens, ce qui permet aux enseignants de l'intégrer naturellement dans leur progression annuelle.",
        "À l'issue du programme, beaucoup d'élèves expriment l'envie de poursuivre avec le Company Program au lycée."
    ]},
    {"slug":"job-shadow-day","title":"Job Shadow Day","eyebrow":"LYCEE & UNIVERSITE · 1 JOURNEE","lead":"Une journée immersive en entreprise pour découvrir un métier réel.","image":"/img/INJAZ-Morocco-youth-2.jpg","body":[
        "Le Job Shadow Day est probablement notre format le plus court - une seule journée - mais l'un des plus puissants en termes d'impact sur l'orientation des jeunes.",
        "Le principe : un lycéen ou étudiant passe une journée complète aux côtés d'un professionnel exerçant un métier qui l'intéresse. Il assiste à ses réunions, observe son quotidien, pose des questions, déjeune avec son équipe.",
        "Ce format demande peu d'engagement aux entreprises partenaires - une seule journée - mais transforme radicalement la perception qu'ont les jeunes de leurs perspectives.",
        "Nous mobilisons chaque année plusieurs centaines de professionnels volontaires pour cette journée nationale."
    ]},
    {"slug":"be-a-banker","title":"Be a Banker","eyebrow":"UNIVERSITE · 18+ · 8-10 SEANCES","lead":"Module de littératie financière : épargne, crédit, budget personnel.","image":"/img/injaz-website.jpg","body":[
        "La littératie financière reste un point faible de la formation initiale, y compris à l'université. Pourtant, dès leurs premiers revenus, les jeunes adultes sont confrontés à des décisions importantes.",
        "Be a Banker comble cette lacune avec un module de huit à dix séances, animé en partenariat avec des cadres du secteur bancaire. Les contenus sont volontairement pratiques : décrypter un relevé de compte, comprendre un TAEG, construire un budget personnel.",
        "Le module aborde aussi les notions plus larges de gestion du risque, d'inflation, et de planification à long terme. L'objectif n'est pas de former des financiers, mais des citoyens financièrement éclairés.",
        "Les retours sont systématiquement très positifs : les étudiants disent y apprendre des choses qu'ils n'avaient jamais vues nulle part ailleurs dans leur cursus."
    ]},
    {"slug":"innovation-camp","title":"Innovation Camp","eyebrow":"UNIVERSITE · 18+ · 24H INTENSIVES","lead":"Hackathon de 24h sur un défi soumis par une entreprise partenaire.","image":"/img/Video-2022-1.gif","body":[
        "L'Innovation Camp est notre format le plus intense. Sur 24 heures non-stop, des équipes mixtes d'étudiants travaillent à résoudre un défi réel soumis par une entreprise partenaire.",
        "Le défi est choisi pour son ancrage réel - c'est un vrai problème de l'entreprise partenaire, qui examinera attentivement les solutions proposées. Les équipes sont volontairement mixtes en termes de filières.",
        "Pendant 24 heures, des mentors-experts circulent entre les équipes pour donner des conseils techniques, méthodologiques, et challenger les hypothèses.",
        "Plusieurs Innovation Camps ont débouché sur des recrutements de jeunes diplômés par l'entreprise-mécène, ou sur la création de startups directement issues des solutions présentées."
    ]},
    {"slug":"career-success","title":"Career Success","eyebrow":"TOUT PUBLIC SCOLAIRE · 6 SEANCES","lead":"Préparation à la recherche d'emploi : CV, entretien, posture, simulation de recrutement.","image":"/img/benevole.jpg","body":[
        "Career Success est un module pratique de préparation à l'insertion professionnelle. Il s'adresse aussi bien aux lycéens en fin de cursus qu'aux étudiants universitaires sur le point de chercher leur premier emploi.",
        "Sur six séances, le module couvre l'essentiel : rédiger un CV qui se démarque, écrire une lettre de motivation efficace, préparer un entretien d'embauche, comprendre les attentes d'un recruteur, gérer sa présence en ligne professionnelle.",
        "Le point fort du module est la simulation de recrutement finale : chaque participant passe un véritable entretien avec un cadre d'entreprise bénévole, sur la base de son CV et d'une offre d'emploi fictive.",
        "Pour beaucoup de jeunes, c'est leur première confrontation à un entretien professionnel. L'exercice est exigeant, mais formateur."
    ]},
]


def render(item, kind):
    body_html = "\n".join("      <p>{0}</p>".format(p) for p in item["body"])
    short = item["title"] if len(item["title"]) < 60 else item["title"][:55] + "..."
    if kind == "news":
        side_title = "Dernières actualités"
        others = [n for n in NEWS if n["slug"] != item["slug"]][:5]
        side_links = "\n".join('        <li><a href="/news/{0}.html">{1}</a></li>'.format(n["slug"], (n["title"][:60] + "...") if len(n["title"]) > 60 else n["title"]) for n in others)
        back, back_label, nav = "news", "News", "news"
    else:
        side_title = "Autres programmes"
        others = [p for p in PROGRAMMES if p["slug"] != item["slug"]]
        side_links = "\n".join('        <li><a href="/programmes/{0}.html">{1}</a></li>'.format(p["slug"], p["title"]) for p in others)
        back, back_label, nav = "programmes", "Nos Programmes", "programmes"
    return TEMPLATE.format(
        title=item["title"], meta=item["lead"], eyebrow=item["eyebrow"],
        lead=item["lead"], image=item["image"], body=body_html,
        side_title=side_title, side_links=side_links,
        back=back, back_label=back_label, nav=nav, short=short,
    )


def main():
    base = "/home/adil/injaz/site"
    os.makedirs(base + "/news", exist_ok=True)
    os.makedirs(base + "/programmes", exist_ok=True)
    for n in NEWS:
        path = "{0}/news/{1}.html".format(base, n["slug"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(n, "news"))
        print("OK", path)
    for p in PROGRAMMES:
        path = "{0}/programmes/{1}.html".format(base, p["slug"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(p, "programme"))
        print("OK", path)
    print("--- TOTAL", len(NEWS) + len(PROGRAMMES), "pages détail générées ---")


if __name__ == "__main__":
    main()
