#!/usr/bin/env python3
"""
Générateur Elementor JSON pour les pages WordPress INJAZ.
Produit du JSON valide pour Elementor 3.x avec des widgets natifs.

Usage (sur la VM, dans le container wpcli) :
    python3 elementor_builder.py
"""
import json
import secrets
import subprocess
import sys
from typing import Any


# ============================================================
# PALETTE (synchro avec le thème enfant)
# ============================================================
C = {
    "primary": "#0F766E",
    "primary_dark": "#0C5E58",
    "secondary": "#14B8A6",
    "accent": "#F59E0B",
    "text": "#1F2937",
    "text_muted": "#4B5563",
    "bg": "#FFFFFF",
    "surface_alt": "#F0FDFA",
    "white": "#FFFFFF",
    "border": "#E5E7EB",
}


# ============================================================
# CORE : helpers de génération JSON Elementor
# ============================================================
def uid() -> str:
    """ID Elementor : 7 chars hex (format standard)."""
    return secrets.token_hex(4)[:7]


def section(elements: list[dict], **settings) -> dict:
    s = {
        "padding": {"unit": "px", "top": "60", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
    }
    s.update(settings)
    return {
        "id": uid(),
        "elType": "section",
        "settings": s,
        "elements": elements,
        "isInner": False,
    }


def column(elements: list[dict], size: int = 100, **settings) -> dict:
    s = {"_column_size": size, "_inline_size": None}
    s.update(settings)
    return {
        "id": uid(),
        "elType": "column",
        "settings": s,
        "elements": elements,
        "isInner": False,
    }


def widget(widget_type: str, settings: dict) -> dict:
    return {
        "id": uid(),
        "elType": "widget",
        "widgetType": widget_type,
        "settings": settings,
        "elements": [],
    }


def heading(title: str, size: str = "h2", align: str = "center", color: str = None, font_size: int = None) -> dict:
    s = {
        "title": title,
        "header_size": size,
        "align": align,
    }
    if color:
        s["title_color"] = color
    if font_size:
        s["typography_typography"] = "custom"
        s["typography_font_size"] = {"unit": "px", "size": font_size}
        s["typography_font_weight"] = "700"
    return widget("heading", s)


def text(html: str, align: str = "left", color: str = None) -> dict:
    s = {"editor": html, "align": align}
    if color:
        s["text_color"] = color
    return widget("text-editor", s)


def button(label: str, url: str = "#", style: str = "primary", align: str = "center") -> dict:
    bg = C["primary"] if style == "primary" else C["accent"]
    s = {
        "text": label,
        "link": {"url": url, "is_external": "", "nofollow": ""},
        "align": align,
        "button_type": "info",
        "background_color": bg,
        "button_text_color": C["white"],
        "border_radius": {"unit": "px", "top": "100", "right": "100", "bottom": "100", "left": "100", "isLinked": True},
        "text_padding": {"unit": "px", "top": "14", "right": "28", "bottom": "14", "left": "28", "isLinked": False},
    }
    return widget("button", s)


def image(url: str, attachment_id: int = None, size: str = "large", align: str = "center") -> dict:
    img = {"url": url}
    if attachment_id:
        img["id"] = attachment_id
    return widget("image", {
        "image": img,
        "image_size": size,
        "align": align,
    })


def icon_box(icon: str, title: str, description: str, link: str = None) -> dict:
    s = {
        "selected_icon": {"value": icon, "library": "fa-solid"},
        "title_text": title,
        "description_text": description,
        "view": "default",
        "primary_color": C["primary"],
        "title_color": C["primary_dark"],
        "description_color": C["text_muted"],
    }
    if link:
        s["link"] = {"url": link, "is_external": "", "nofollow": ""}
    return widget("icon-box", s)


def image_box(img_url: str, attachment_id: int, title: str, description: str, link: str = None) -> dict:
    s = {
        "image": {"id": attachment_id, "url": img_url},
        "image_size": "medium",
        "title_text": title,
        "description_text": description,
        "title_color": C["primary_dark"],
        "description_color": C["text_muted"],
    }
    if link:
        s["link"] = {"url": link, "is_external": "", "nofollow": ""}
    return widget("image-box", s)


def divider() -> dict:
    return widget("divider", {
        "color": C["primary"],
        "weight": {"unit": "px", "size": 2},
        "gap": {"unit": "px", "size": 30},
    })


def spacer(height: int = 40) -> dict:
    return widget("spacer", {"space": {"unit": "px", "size": height}})


def video_youtube(yt_id: str) -> dict:
    return widget("video", {
        "youtube_url": f"https://www.youtube.com/watch?v={yt_id}",
        "show_image_overlay": "yes",
        "lightbox": "yes",
    })


# ============================================================
# HELPERS DE COMPOSITION — sections réutilisables
# ============================================================
def hero_section(title: str, subtitle: str, cta_label: str = "En savoir plus", cta_url: str = "/sengager/", bg_image: str = None) -> dict:
    """Hero plein écran : fond vert primaire + titre blanc + sous-titre + CTA blanc."""
    bg_settings = {
        "background_background": "classic",
        "background_color": C["primary"],
    }
    if bg_image:
        bg_settings.update({
            "background_image": {"url": bg_image},
            "background_overlay_background": "classic",
            "background_overlay_color": "rgba(15, 118, 110, 0.85)",
            "background_overlay_opacity": {"unit": "px", "size": 1},
        })
    return section(
        [column([
            heading(title, "h1", align="center", color=C["white"], font_size=56),
            text(f'<p style="font-size:20px;color:#fff;text-align:center;max-width:720px;margin:0 auto;">{subtitle}</p>'),
            spacer(20),
            {**button(cta_label, cta_url, style="primary"), "settings": {
                **button(cta_label, cta_url, style="primary")["settings"],
                "background_color": C["white"],
                "button_text_color": C["primary"],
            }},
        ])],
        padding={"unit": "px", "top": "120", "right": "0", "bottom": "120", "left": "0", "isLinked": False},
        **bg_settings,
    )


def text_section(title: str, paragraphs: list[str], align: str = "left", bg: str = "white") -> dict:
    bg_color = C["bg"] if bg == "white" else C["surface_alt"]
    widgets = [heading(title, "h2", align=align, color=C["primary"], font_size=36)]
    for p in paragraphs:
        widgets.append(text(f"<p>{p}</p>", align=align, color=C["text"]))
    return section(
        [column(widgets)],
        background_background="classic",
        background_color=bg_color,
    )


def cards_section(title: str, intro: str, cards: list[dict], cols: int = 3, bg: str = "white") -> dict:
    """cards = [{'icon': 'fa-rocket', 'title': '...', 'description': '...', 'link': '/...'}, ...]"""
    bg_color = C["bg"] if bg == "white" else C["surface_alt"]
    intro_widgets = [
        heading(title, "h2", align="center", color=C["primary"], font_size=36),
        text(f'<p style="text-align:center;max-width:640px;margin:0 auto;">{intro}</p>', align="center"),
        spacer(40),
    ]
    columns = []
    col_size = 100 // cols
    for c in cards:
        if c.get("image_url"):
            w = image_box(c["image_url"], c.get("image_id", 0), c["title"], c.get("description", ""), c.get("link"))
        else:
            w = icon_box(c.get("icon", "fas fa-circle"), c["title"], c.get("description", ""), c.get("link"))
        columns.append(column([w], size=col_size))

    return section(
        [column(intro_widgets)] + [section([column(columns)], padding={"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": False})] if False else [column(intro_widgets), *columns],
        background_background="classic",
        background_color=bg_color,
        structure=str(cols * 10) if cols > 1 else "10",
    )


def cards_row(cards: list[dict], cols: int = 3, bg: str = "white") -> dict:
    """Une seule rangée de cards, sans intro."""
    bg_color = C["bg"] if bg == "white" else C["surface_alt"]
    col_size = 100 // cols
    columns = []
    for c in cards:
        if c.get("image_url"):
            w = image_box(c["image_url"], c.get("image_id", 0), c["title"], c.get("description", ""), c.get("link"))
        else:
            w = icon_box(c.get("icon", "fas fa-circle"), c["title"], c.get("description", ""), c.get("link"))
        columns.append(column([w], size=col_size))
    return section(
        columns,
        background_background="classic",
        background_color=bg_color,
        structure=str(cols * 10),
    )


def stats_band(stats: list[dict]) -> dict:
    """stats = [{'num': '250 000+', 'label': 'Jeunes formés'}, ...]"""
    bg_settings = {
        "background_background": "gradient",
        "background_color": C["primary_dark"],
        "background_color_b": C["primary"],
        "background_gradient_angle": {"unit": "deg", "size": 135},
    }
    cols = []
    col_size = 100 // len(stats)
    for s in stats:
        cols.append(column([
            heading(s["num"], "h2", align="center", color=C["white"], font_size=48),
            text(f'<p style="text-align:center;color:rgba(255,255,255,0.9);">{s["label"]}</p>', align="center"),
        ], size=col_size))
    return section(
        cols,
        structure=str(len(stats) * 10),
        padding={"unit": "px", "top": "60", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
        **bg_settings,
    )


def cta_band(title: str, subtitle: str, button_label: str = "Engagez-vous", button_url: str = "/sengager/") -> dict:
    btn = button(button_label, button_url)
    btn["settings"]["background_color"] = C["white"]
    btn["settings"]["button_text_color"] = C["primary"]
    return section(
        [column([
            heading(title, "h2", align="center", color=C["white"], font_size=36),
            text(f'<p style="text-align:center;color:rgba(255,255,255,0.92);max-width:640px;margin:0 auto;">{subtitle}</p>', align="center"),
            spacer(20),
            btn,
        ])],
        background_background="gradient",
        background_color=C["primary_dark"],
        background_color_b=C["primary"],
        background_gradient_angle={"unit": "deg", "size": 135},
        padding={"unit": "px", "top": "80", "right": "0", "bottom": "80", "left": "0", "isLinked": False},
    )


# ============================================================
# COMPOSEURS DE PAGES
# ============================================================
def page_accueil() -> list[dict]:
    return [
        hero_section(
            "Donner à chaque jeune les moyens d'entreprendre sa propre réussite",
            "Nous formons les élèves et étudiants marocains à l'entrepreneuriat, à l'employabilité et à la littératie financière.",
            "Devenir bénévole", "/sengager/",
        ),
        stats_band([
            {"num": "250 000+", "label": "Jeunes formés"},
            {"num": "3 200", "label": "Bénévoles actifs"},
            {"num": "1 500", "label": "Établissements"},
            {"num": "120", "label": "Entreprises"},
        ]),
        text_section(
            "Notre mission",
            [
                "Au croisement de l'école et du monde professionnel, nous bâtissons des passerelles concrètes : modules en classe, mentorat par des cadres d'entreprise, compétitions de junior-entreprises et accompagnement post-bac.",
                "Notre conviction : exposés tôt à la réalité du travail et de l'initiative, les jeunes développent les bons réflexes pour construire un projet.",
            ],
            align="left",
        ),
        cards_section(
            "Nos programmes",
            "Trois plateformes pensées comme un continuum, du premier contact avec l'entrepreneuriat jusqu'à la création de sa première activité.",
            [
                {"icon": "fas fa-graduation-cap", "title": "INJAZ Academy", "description": "Modules d'éveil entrepreneurial en classe, animés par des cadres bénévoles.", "link": "/academy/"},
                {"icon": "fas fa-rocket", "title": "INJAZ Factory", "description": "Incubateur 6 mois pour les 18-30 ans porteurs de projet.", "link": "/factory/"},
                {"icon": "fas fa-handshake", "title": "Cellule ministérielle", "description": "Partenariat-cadre avec le Ministère de l'Éducation Nationale.", "link": "/ministere/"},
            ],
            bg="alt",
        ),
        cta_band(
            "Prêt à changer la trajectoire d'un jeune ?",
            "Que vous soyez entreprise, bénévole, enseignant ou ancien participant, votre engagement multiplie notre impact.",
        ),
    ]


def page_injaz_morocco() -> list[dict]:
    return [
        hero_section(
            "INJAZ Al Maghrib",
            "Vingt années à connecter le monde de l'école et celui de l'entreprise pour que la jeunesse marocaine devienne actrice de son avenir.",
            "Découvrir nos programmes", "/nos-programmes/",
        ),
        text_section(
            "Notre mission",
            [
                "INJAZ Al Maghrib est une association à but non lucratif qui prépare la jeunesse marocaine à réussir dans une économie mondiale. Affiliée au réseau international Junior Achievement Worldwide.",
                "Nous déployons au Maroc des programmes d'éducation à l'entrepreneuriat, à l'employabilité et à la littératie financière, animés bénévolement par des cadres du monde de l'entreprise.",
            ],
        ),
        text_section(
            "Comment nous travaillons",
            [
                "Notre modèle repose sur trois acteurs : les enseignants qui ouvrent leur classe et inscrivent les modules dans la progression pédagogique ; les bénévoles d'entreprise qui animent les séances et accompagnent les projets ; notre équipe permanente qui coordonne, forme les bénévoles et mesure l'impact.",
                "Tous nos contenus sont alignés avec les référentiels de l'Éducation Nationale et adaptés au contexte marocain : études de cas locales, intervenants issus du tissu économique régional, supports en arabe et en français.",
            ],
            bg="alt",
        ),
    ]


def page_nos_programmes() -> list[dict]:
    return [
        hero_section(
            "Un parcours pour chaque jeune",
            "Du collège à l'insertion professionnelle : trois plateformes pensées comme un continuum.",
        ),
        cards_section(
            "Nos plateformes",
            "Choisissez la porte d'entrée la plus adaptée à votre projet.",
            [
                {"icon": "fas fa-graduation-cap", "title": "INJAZ Academy", "description": "Modules scolaires et universitaires animés en classe.", "link": "/academy/"},
                {"icon": "fas fa-rocket", "title": "INJAZ Factory", "description": "Incubateur 6 mois pour porteurs de projet 18-30 ans.", "link": "/factory/"},
                {"icon": "fas fa-handshake", "title": "Cellule ministérielle", "description": "Partenariat institutionnel avec le Ministère.", "link": "/ministere/"},
            ],
        ),
        cards_section(
            "Modules INJAZ Academy",
            "Six modules phares déclinés du collège à l'université.",
            [
                {"icon": "fas fa-lightbulb", "title": "It's My Business", "description": "Collège · premier contact avec l'entrepreneuriat.", "link": "/programmes/its-my-business/"},
                {"icon": "fas fa-briefcase", "title": "Company Program", "description": "Lycée · créer une vraie mini-entreprise sur 1 an.", "link": "/programmes/company-program/"},
                {"icon": "fas fa-user-tie", "title": "Job Shadow Day", "description": "Lycée & univ · une journée immersive en entreprise.", "link": "/programmes/job-shadow-day/"},
                {"icon": "fas fa-coins", "title": "Be a Banker", "description": "Université · littératie financière.", "link": "/programmes/be-a-banker/"},
                {"icon": "fas fa-bolt", "title": "Innovation Camp", "description": "Université · hackathon 24h.", "link": "/programmes/innovation-camp/"},
                {"icon": "fas fa-file-signature", "title": "Career Success", "description": "Préparation à l'insertion professionnelle.", "link": "/programmes/career-success/"},
            ],
            bg="alt",
        ),
    ]


def page_sengager() -> list[dict]:
    return [
        hero_section(
            "S'engager avec INJAZ",
            "Donner du temps, du savoir ou des moyens. Il n'y a pas de petit engagement quand il s'agit de la prochaine génération.",
            "Devenir bénévole", "/sengager/#benevole",
        ),
        cards_section(
            "Trois manières de s'engager",
            "Particulier, entreprise ou donateur : choisis ton mode d'engagement.",
            [
                {"icon": "fas fa-hands-helping", "title": "Bénévolat", "description": "3-5h par mois pour animer en classe. Formés par nos équipes, supports prêts à l'emploi.", "link": "/sengager/#benevole"},
                {"icon": "fas fa-building", "title": "Partenariat entreprise", "description": "Mobilisez vos collaborateurs et sponsorisez un programme à fort impact.", "link": "/sengager/#entreprise"},
                {"icon": "fas fa-heart", "title": "Don", "description": "Chaque don finance des heures de programme, des manuels et des bourses.", "link": "/sengager/#don"},
            ],
        ),
        cta_band(
            "Une demi-journée par mois suffit",
            "Cinq heures de votre temps peuvent transformer le destin d'une dizaine de jeunes.",
        ),
    ]


def page_bibliotheque() -> list[dict]:
    return [
        hero_section(
            "Bibliothèque",
            "Rapports annuels, appels d'offres, supports pédagogiques, documents institutionnels. Tout est ici, en libre accès.",
        ),
        cards_section(
            "Nos rapports annuels",
            "Rédigés en toute transparence, nos rapports annuels relatent notre activité, sa gestion, et permettent de faire le bilan de chaque année.",
            [
                {"icon": "fas fa-file-pdf", "title": "Rapport 2023-2024", "description": "Bilan d'activité, chiffres clés, impact.", "link": "#"},
                {"icon": "fas fa-file-pdf", "title": "Rapport 2022-2023", "description": "Année du cap des 200 000 jeunes accompagnés.", "link": "#"},
                {"icon": "fas fa-file-pdf", "title": "Rapport 2021-2022", "description": "Retour à la dynamique pré-COVID.", "link": "#"},
            ],
            bg="alt",
        ),
        cards_section(
            "Documents officiels",
            "Statuts, conventions, chartes — tous les documents fondateurs d'INJAZ Al Maghrib.",
            [
                {"icon": "fas fa-file-alt", "title": "Statuts de l'association", "description": "Document officiel constitutif.", "link": "#"},
                {"icon": "fas fa-file-contract", "title": "Convention Ministère", "description": "Convention-cadre signée en 2023.", "link": "#"},
                {"icon": "fas fa-palette", "title": "Charte graphique", "description": "Logo, palette, typographie.", "link": "#"},
            ],
        ),
    ]


def page_contacts() -> list[dict]:
    return [
        hero_section(
            "Contact",
            "Une question, une demande de partenariat, une candidature : choisissez le bon canal et nous reviendrons vers vous rapidement.",
        ),
        cards_section(
            "Comment nous joindre",
            "Le siège national se trouve à Casablanca. L'équipe permanente vous accueille du lundi au vendredi, 9h-18h.",
            [
                {"icon": "fas fa-envelope", "title": "Email général", "description": "injazmorocco@injaz-morocco.org", "link": "mailto:injazmorocco@injaz-morocco.org"},
                {"icon": "fas fa-phone", "title": "Téléphone", "description": "+212 5 22 00 00 00", "link": "tel:+212522000000"},
                {"icon": "fas fa-map-marker-alt", "title": "Adresse", "description": "Casablanca, Maroc"},
            ],
        ),
        cards_section(
            "Antennes régionales",
            "Au plus près du terrain : nos coordinateurs régionaux.",
            [
                {"icon": "fas fa-building", "title": "Casablanca-Settat", "description": "Hub historique. casa@injaz-morocco.org"},
                {"icon": "fas fa-building", "title": "Rabat-Salé-Kénitra", "description": "Coopérations institutionnelles. rabat@injaz-morocco.org"},
                {"icon": "fas fa-building", "title": "Marrakech-Safi", "description": "Programmes ruraux. marrakech@injaz-morocco.org"},
            ],
            bg="alt",
        ),
    ]


def page_academy() -> list[dict]:
    return [
        hero_section(
            "INJAZ Academy",
            "Notre plateforme scolaire et universitaire : des programmes structurés, animés en classe par des cadres bénévoles.",
        ),
        text_section(
            "Une démarche concrète",
            [
                "Six modules phares déclinés du collège à l'université, chacun co-animé par un enseignant et un cadre bénévole d'entreprise.",
                "Les contenus sont alignés avec les référentiels de l'Éducation Nationale et intégrables dans la progression annuelle.",
            ],
        ),
        cards_section(
            "Les modules Academy",
            "Six programmes, six tranches d'âge, une logique commune : exposer les jeunes au monde de l'entreprise et de l'initiative.",
            [
                {"icon": "fas fa-lightbulb", "title": "It's My Business", "description": "Collège · 13-15 ans.", "link": "/programmes/its-my-business/"},
                {"icon": "fas fa-briefcase", "title": "Company Program", "description": "Lycée · 16-18 ans.", "link": "/programmes/company-program/"},
                {"icon": "fas fa-user-tie", "title": "Job Shadow Day", "description": "1 journée immersive.", "link": "/programmes/job-shadow-day/"},
                {"icon": "fas fa-coins", "title": "Be a Banker", "description": "Université · 18+.", "link": "/programmes/be-a-banker/"},
                {"icon": "fas fa-bolt", "title": "Innovation Camp", "description": "Hackathon 24h.", "link": "/programmes/innovation-camp/"},
                {"icon": "fas fa-file-signature", "title": "Career Success", "description": "Insertion pro.", "link": "/programmes/career-success/"},
            ],
            bg="alt",
        ),
    ]


def page_factory() -> list[dict]:
    return [
        hero_section(
            "INJAZ Factory",
            "Notre incubateur pour les 18-30 ans qui ont une idée et veulent la transformer en projet viable, en six mois d'accompagnement intensif.",
            "Candidater", "/factory/#candidater",
        ),
        text_section(
            "De l'idée brute au premier client",
            [
                "INJAZ Factory accueille deux promotions par an. Chaque promotion sélectionne une trentaine de porteurs de projet, mixtes en termes de profils, de secteurs et de régions d'origine.",
                "Six mois d'accompagnement : bootcamp d'idéation, mentorat individuel hebdomadaire avec un cadre senior, ateliers techniques, Demo Day final devant investisseurs.",
            ],
        ),
        cards_section(
            "Le parcours en 4 étapes",
            "Six mois rythmés par des phases successives, du diagnostic d'idée au lancement commercial.",
            [
                {"icon": "fas fa-seedling", "title": "Mois 1 : Idéation", "description": "Bootcamp 5 jours, business model canvas, sélection finale."},
                {"icon": "fas fa-hammer", "title": "Mois 2-3 : Construction", "description": "Étude de marché terrain, prototypage, premiers clients."},
                {"icon": "fas fa-chart-line", "title": "Mois 4-5 : Lancement", "description": "Mise sur le marché, premier CA, ajustement modèle."},
                {"icon": "fas fa-trophy", "title": "Mois 6 : Demo Day", "description": "Pitch final devant jury d'investisseurs."},
            ],
            bg="alt",
        ),
    ]


def page_ministere() -> list[dict]:
    return [
        hero_section(
            "Cellule ministérielle",
            "Convention-cadre avec le Ministère de l'Éducation Nationale pour démultiplier la culture entrepreneuriale dans l'école publique.",
        ),
        text_section(
            "Un partenariat institutionnel structurant",
            [
                "La convention signée en 2023 entre INJAZ Al Maghrib et le Ministère formalise une coopération qui existait depuis l'origine de l'association.",
                "Elle permet l'intégration de nos modules au parcours d'orientation des lycées publics, sans temps additionnel imposé aux familles.",
            ],
        ),
        cards_section(
            "Trois axes opérationnels",
            "Comment se déploie concrètement le partenariat avec le Ministère.",
            [
                {"icon": "fas fa-graduation-cap", "title": "Intégration cursus", "description": "Reconnaissance dans le parcours d'orientation des élèves."},
                {"icon": "fas fa-chalkboard-teacher", "title": "Formation des cadres", "description": "Inspecteurs et chefs d'établissement sensibilisés."},
                {"icon": "fas fa-edit", "title": "Co-conception", "description": "Cellule mixte INJAZ-Ministère qui valide les contenus."},
            ],
            bg="alt",
        ),
    ]


def page_partenaires() -> list[dict]:
    return [
        hero_section(
            "Nos partenaires",
            "Sans eux, rien ne serait possible. Entreprises, fondations, institutions et écoles partagent avec nous la conviction qu'investir dans la jeunesse, c'est investir dans le Maroc.",
        ),
        cards_section(
            "Trois manières de devenir partenaire",
            "Que vous soyez une entreprise, une institution ou une fondation : il existe un mode d'engagement adapté.",
            [
                {"icon": "fas fa-users", "title": "Engagement humain", "description": "Donner à vos cadres la possibilité de transmettre.", "link": "/sengager/"},
                {"icon": "fas fa-coins", "title": "Engagement financier", "description": "Sponsoriser un programme ou une région."},
                {"icon": "fas fa-handshake", "title": "Engagement institutionnel", "description": "Co-construire un dispositif sur mesure."},
            ],
            bg="alt",
        ),
    ]


def page_medias() -> list[dict]:
    return [
        hero_section(
            "Médias",
            "Plongez dans l'ambiance des compétitions, ateliers et événements INJAZ à travers le Royaume.",
        ),
        text_section(
            "Espace presse",
            [
                "Vous êtes journaliste et souhaitez couvrir une activité INJAZ ? Notre service communication est à votre disposition.",
                "Pour toute sollicitation média, interview ou demande de visuels : presse@injaz-morocco.org",
            ],
        ),
    ]


def page_boutique() -> list[dict]:
    return [
        hero_section(
            "Boutique solidaire",
            "Chaque achat soutient une junior-entreprise INJAZ et finance l'accompagnement de la prochaine génération.",
        ),
        text_section(
            "Les créations de nos junior-entreprises",
            [
                "Les produits proposés ici sont réalisés par les équipes du Company Program — de vraies mini-entreprises créées et gérées par des lycéens et lycéennes marocains.",
                "Acheter, c'est valider concrètement leur travail et leur permettre d'apprendre les notions de logistique, vente et service client.",
            ],
            bg="alt",
        ),
    ]


def page_mentions() -> list[dict]:
    return [
        hero_section(
            "Mentions légales",
            "Informations éditoriales et hébergement.",
        ),
        text_section(
            "Éditeur du site",
            [
                "Le présent site est édité par INJAZ Al Maghrib, association à but non lucratif de droit marocain.",
                "Siège social : Casablanca, Maroc.",
                "Directeur de la publication : la Présidence d'INJAZ Al Maghrib.",
            ],
        ),
        text_section(
            "Hébergement",
            [
                "Le site est hébergé sur infrastructure cloud sécurisée, derrière Cloudflare pour la performance et la protection contre les attaques.",
                "Pour toute question technique : webmaster@injaz-morocco.org",
            ],
            bg="alt",
        ),
    ]


def page_privacy() -> list[dict]:
    return [
        hero_section(
            "Politique de confidentialité",
            "Comment nous collectons, utilisons et protégeons vos données personnelles, en conformité avec le RGPD et la loi 09-08.",
        ),
        text_section(
            "Données collectées",
            [
                "Lors de l'utilisation de ce site, nous pouvons collecter : votre adresse IP (à des fins statistiques anonymisées via Matomo), les informations que vous nous communiquez via les formulaires de contact ou de candidature.",
                "Aucune donnée n'est transmise à des tiers commerciaux. Nous n'utilisons pas de trackers publicitaires.",
            ],
        ),
        text_section(
            "Vos droits",
            [
                "Conformément au RGPD et à la loi marocaine 09-08, vous disposez d'un droit d'accès, de rectification, de suppression et de portabilité de vos données personnelles.",
                "Pour exercer ces droits : privacy@injaz-morocco.org",
            ],
            bg="alt",
        ),
        text_section(
            "Cookies",
            [
                "Ce site utilise des cookies strictement nécessaires à son fonctionnement et, sous réserve de votre consentement, des cookies de mesure d'audience (Matomo, hébergé en interne).",
                "Vous pouvez à tout moment modifier vos préférences via le bandeau de gestion des cookies en bas de page.",
            ],
        ),
    ]


# ============================================================
# COMPOSEUR GÉNÉRIQUE pour news et programmes (CPT)
# ============================================================
def detail_page(title: str, subtitle: str, paragraphs: list[str], related_title: str = None, related_items: list[dict] = None) -> list[dict]:
    sections = [
        hero_section(title, subtitle),
        text_section("À propos de cet article", paragraphs[:2]),
        text_section("Pour aller plus loin", paragraphs[2:]) if len(paragraphs) > 2 else text_section("Suite", ["Plus de contenu à venir."]),
    ]
    if related_items:
        sections.append(cards_row(related_items, cols=3, bg="alt"))
    return sections


# ============================================================
# INJECTION VIA WP-CLI
# ============================================================
def wp_cli(*args: str) -> str:
    """Exécute une commande wp-cli dans le container injaz_wp_cli."""
    cmd = ["docker", "exec", "injaz_wp_cli", "wp"] + list(args) + ["--path=/var/www/html"]
    return subprocess.check_output(cmd, text=True).strip()


def get_page_id(slug: str, post_type: str = "page") -> int | None:
    out = wp_cli("post", "list", f"--post_type={post_type}", f"--name={slug}", "--field=ID")
    return int(out) if out.strip() else None


def apply_elementor(post_id: int, elements: list[dict]) -> None:
    """Injecte _elementor_data et flags Elementor pour qu'une page soit éditée par Elementor."""
    data_json = json.dumps(elements, ensure_ascii=False)
    # Écrit dans un fichier temp puis update via --from-file pour éviter problèmes d'escape
    with open(f"/tmp/elementor_{post_id}.json", "w", encoding="utf-8") as f:
        f.write(data_json)
    subprocess.run(["docker", "cp", f"/tmp/elementor_{post_id}.json", f"injaz_wp_cli:/tmp/elementor_{post_id}.json"], check=True)
    subprocess.run(["docker", "exec", "injaz_wp_cli", "wp", "post", "meta", "update", str(post_id), "_elementor_data", f"--meta-value=$(cat /tmp/elementor_{post_id}.json)", "--path=/var/www/html"], shell=False, check=False)
    # Méthode plus fiable : via fichier
    cmd = [
        "docker", "exec", "injaz_wp_cli", "sh", "-c",
        f"wp post meta update {post_id} _elementor_data \"$(cat /tmp/elementor_{post_id}.json)\" --path=/var/www/html"
    ]
    subprocess.run(cmd, check=False)
    # Flags Elementor
    wp_cli("post", "meta", "update", str(post_id), "_elementor_edit_mode", "builder")
    wp_cli("post", "meta", "update", str(post_id), "_elementor_template_type", "wp-page")
    wp_cli("post", "meta", "update", str(post_id), "_elementor_version", "3.27.0")


# ============================================================
# MAIN
# ============================================================
PAGES = {
    "accueil": page_accueil,
    "injaz-morocco": page_injaz_morocco,
    "nos-programmes": page_nos_programmes,
    "sengager": page_sengager,
    "bibliotheque": page_bibliotheque,
    "contacts": page_contacts,
    "academy": page_academy,
    "factory": page_factory,
    "ministere": page_ministere,
    "partenaires": page_partenaires,
    "medias": page_medias,
    "boutique": page_boutique,
    "mentions-legales": page_mentions,
    "politique-confidentialite": page_privacy,
}


def main():
    print("===== INJECTION ELEMENTOR DANS TOUTES LES PAGES =====")
    for slug, builder in PAGES.items():
        pid = get_page_id(slug, "page")
        if not pid:
            print(f"  SKIP    page/{slug} (introuvable)")
            continue
        elements = builder()
        apply_elementor(pid, elements)
        print(f"  DONE    page/{slug} (ID {pid}) — {len(elements)} sections")

    # CPT news : template générique
    news_paragraphs = {
        "company-program-finale-2025": ["Trois jours d'intenses pitchs à Marrakech, devant un jury composé de chefs d'entreprise et d'investisseurs.", "Vingt-trois junior-entreprises ont défendu leurs projets.", "Cette édition s'est distinguée par la diversité des secteurs."],
        "assemblee-generale-2026": ["La gouvernance d'INJAZ Al Maghrib a adopté à l'unanimité la feuille de route triennale 2026-2028.", "Cap sur 100 000 nouveaux jeunes accompagnés d'ici fin 2028.", "Un effort particulier sera porté sur les zones rurales."],
        "yec-caire-2025": ["L'édition 2025 de la Youth Entrepreneurship Celebration s'est tenue au Caire et a rassemblé 15 pays.", "Deux équipes marocaines distinguées avec un prix régional.", "Une expérience formatrice unique pour nos jeunes."],
        "factory-oujda-printemps": ["Notre incubateur INJAZ Factory s'étend à l'Oriental avec l'ouverture officielle d'un pôle régional à Oujda.", "Vingt porteurs de projet sélectionnés pour la promotion de printemps.", "Bonne route à cette nouvelle promotion."],
        "partenariat-secteur-agricole": ["INJAZ et un acteur majeur du secteur agricole ont signé un protocole d'accord triennal.", "Programme dédié aux jeunes ruraux dans trois régions pilotes.", "L'entrepreneuriat ne se résume pas aux start-up urbaines."],
        "portraits-benevoles": ["Trois bénévoles racontent ce que leur a appris l'animation en classe.", "Karim, Sanaa et Youssef : trois profils, trois métiers, une même conviction.", "Le bénévolat est au cœur du modèle INJAZ."],
        "innovation-camp-mobilite": ["Cent étudiants, six équipes finalistes, un défi soumis par une grande entreprise du transport.", "Vingt-quatre heures pour repenser la mobilité urbaine.", "Les meilleures équipes bénéficient d'un accompagnement post-événement."],
        "rapport-impact-2025": ["Le rapport d'impact 2025 est en ligne, fruit d'un travail avec un cabinet d'évaluation indépendant.", "La barre des 250 000 jeunes accompagnés depuis 2007 est franchie.", "Des pistes d'amélioration sont aussi identifiées."],
        "reunion-alumni-2026": ["Pour la troisième année consécutive, 400 alumni rassemblés à Casablanca.", "Témoignages, panels et networking pour la communauté grandissante.", "La prochaine édition se tiendra à Marrakech."],
    }
    for slug, paragraphs in news_paragraphs.items():
        pid = get_page_id(slug, "injaz_news")
        if not pid:
            continue
        elements = detail_page(slug.replace("-", " ").title(), paragraphs[0], paragraphs)
        apply_elementor(pid, elements)
        print(f"  DONE    news/{slug} (ID {pid})")

    # CPT programmes : template générique
    prog_paragraphs = {
        "company-program": ["Le programme emblématique d'INJAZ : créer une véritable mini-entreprise sur une année scolaire.", "Lycée, 16-18 ans, 6 mois d'accompagnement.", "Compétitions régionales puis nationales, et meilleures équipes au YEC régional."],
        "its-my-business": ["Premier contact des collégiens avec l'idée d'entreprise.", "Collège, 13-15 ans, 6-8 séances animées par un bénévole.", "Alignement avec les compétences transversales du parcours d'orientation."],
        "job-shadow-day": ["Une journée immersive en entreprise pour découvrir un métier réel.", "Lycée et université, 1 journée.", "Format court mais puissant en termes d'impact sur l'orientation."],
        "be-a-banker": ["Module de littératie financière pour étudiants.", "Université, 18+, 8-10 séances en partenariat avec des cadres bancaires.", "Notions pratiques : budget, épargne, crédit, gestion du risque."],
        "innovation-camp": ["Hackathon de 24h sur un défi soumis par une entreprise partenaire.", "Université, 18+, équipes mixtes inter-filières.", "Plusieurs Camps ont débouché sur des recrutements ou des startups."],
        "career-success": ["Préparation à la recherche d'emploi : CV, entretien, posture.", "Tout public scolaire et étudiant, 6 séances.", "Simulation de recrutement finale avec un cadre bénévole."],
    }
    for slug, paragraphs in prog_paragraphs.items():
        pid = get_page_id(slug, "injaz_programme")
        if not pid:
            continue
        elements = detail_page(slug.replace("-", " ").title(), paragraphs[0], paragraphs)
        apply_elementor(pid, elements)
        print(f"  DONE    programmes/{slug} (ID {pid})")

    print("\n===== TERMINE =====")
    print("Toutes les pages ont _elementor_data + _elementor_edit_mode=builder")
    print("Tu peux maintenant ouvrir n'importe quelle page dans Elementor pour l'éditer visuellement.")


if __name__ == "__main__":
    main()
