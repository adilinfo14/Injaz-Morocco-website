#!/usr/bin/env python3
"""
Générateur Elementor v2 — pages riches avec images réelles (médiathèque WP).
Reproduit visuellement le site statique original avec widgets natifs Elementor.
"""
import json
import secrets
import subprocess

# ============================================================
# PALETTE (synchro thème enfant)
# ============================================================
C = {
    "primary": "#0F766E",
    "primary_dark": "#0C5E58",
    "secondary": "#14B8A6",
    "accent": "#F59E0B",
    "text": "#1F2937",
    "text_muted": "#4B5563",
    "white": "#FFFFFF",
    "surface_alt": "#F0FDFA",
    "border": "#E5E7EB",
}

SITE_URL = "https://injazmorocco.noschoixpourvous.com"

# ============================================================
# MAPPING MEDIAS WP (id -> url)
# ============================================================
def media(slug_or_id) -> dict:
    """Helper : retourne {'id': N, 'url': '...'} pour Elementor."""
    if isinstance(slug_or_id, int):
        return {"id": slug_or_id, "url": f"{SITE_URL}/wp-content/uploads/2026/05/file.jpg"}
    # mapping nom de fichier (sans extension) -> ID WP
    m = {
        "injaz-morocco-youth-2": 16,
        "injaz-team2": 31,
        "injazAcademy": 35,
        "injazFactory": 63,
        "ministere-injaz": 38,
        "injaz-website": 33,
        "injaz-website-benevole": 32,
        "injaz-youth": 34,
        "injaz-rapport": 30,
        "injaz-AF": 28,
        "benevole": 27,
        "15-ans-injaz": 9,
        "Assemblee-generale": 43,
        "video-2022-1": 79,
        "MEN-18": 57,
        "ministre-scaled": 99,
        # Avatars témoignages
        "douaa": 96,
        "Adil-HASSANI": 84,
        "laila-abouzaid": 36,
        "Sanaa-LOUADIA-site": 21,
        "Team-injaz-meriem": 24,
        "Team-injaz-imad": 23,
        "KENZA": 17,
        "Yasmina-Ghazal": 94,
        # Partners logos
        "logo-GCAM": 66,
        "GBAM_LOGO": 14,
        "Logo_Fondation-5": 56,
        "LOGO-NAREVA": 55,
        "VivoEnergy_Logo": 59,
        "microsoft": 37,
        "inwi": 65,
        "redacom": 70,
        "almada-injaz": 26,
        "ziad": 77,
        "VivoEnergy_Recompense": 60,
        "injaz-morocco-partenaire": 29,
        # News images
        "BANNDT217": 48,
        "WhatsApp-2025-11-13": 45,
        "WhatsApp-2022-11-03": 44,
        "Capture-decran-2025-11-19": 49,
        "White-and-Black-LinkedIn": 62,
    }
    if slug_or_id in m:
        attachment_id = m[slug_or_id]
        # Construction URL - on connaît le pattern d'upload, mais le format précis vient de WP
        return {"id": attachment_id, "url": f"{SITE_URL}/wp-content/uploads/2026/05/{slug_or_id}.jpg"}
    return {"id": 0, "url": ""}


# ============================================================
# CORE
# ============================================================
def uid() -> str:
    return secrets.token_hex(4)[:7]


def section(elements: list, **settings) -> dict:
    s = {"padding": {"unit": "px", "top": "60", "right": "0", "bottom": "60", "left": "0", "isLinked": False}}
    s.update(settings)
    return {"id": uid(), "elType": "section", "settings": s, "elements": elements, "isInner": False}


def column(elements: list, size: int = 100, **settings) -> dict:
    s = {"_column_size": size, "_inline_size": None}
    s.update(settings)
    return {"id": uid(), "elType": "column", "settings": s, "elements": elements, "isInner": False}


def widget(widget_type: str, settings: dict) -> dict:
    return {"id": uid(), "elType": "widget", "widgetType": widget_type, "settings": settings, "elements": []}


def heading(title: str, size: str = "h2", align: str = "center", color: str = None, font_size: int = None) -> dict:
    s = {"title": title, "header_size": size, "align": align}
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


def button(label: str, url: str = "#", color_bg: str = None, color_text: str = None, align: str = "center") -> dict:
    s = {
        "text": label,
        "link": {"url": url, "is_external": "", "nofollow": ""},
        "align": align,
        "background_color": color_bg or C["primary"],
        "button_text_color": color_text or C["white"],
        "border_radius": {"unit": "px", "top": "100", "right": "100", "bottom": "100", "left": "100", "isLinked": True},
        "text_padding": {"unit": "px", "top": "14", "right": "28", "bottom": "14", "left": "28", "isLinked": False},
    }
    return widget("button", s)


def image_widget(att_id: int, align: str = "center", size: str = "large") -> dict:
    return widget("image", {
        "image": {"id": att_id, "url": ""},  # url vide -> WP regen
        "image_size": size,
        "align": align,
        "image_border_radius": {"unit": "px", "top": "14", "right": "14", "bottom": "14", "left": "14", "isLinked": True},
    })


def image_box(att_id: int, title: str, description: str, link: str = None) -> dict:
    s = {
        "image": {"id": att_id, "url": ""},
        "image_size": "medium",
        "title_text": title,
        "description_text": description,
        "position": "top",
        "title_color": C["primary_dark"],
        "description_color": C["text_muted"],
        "image_space": {"unit": "px", "size": 16},
    }
    if link:
        s["link"] = {"url": link, "is_external": "", "nofollow": ""}
    return widget("image-box", s)


def testimonial(quote: str, name: str, role: str, avatar_id: int) -> dict:
    return widget("testimonial", {
        "testimonial_content": quote,
        "testimonial_name": name,
        "testimonial_job": role,
        "testimonial_image": {"id": avatar_id, "url": ""},
        "testimonial_alignment": "center",
        "content_color": C["text"],
        "name_color": C["primary_dark"],
        "job_color": C["text_muted"],
    })


def video_widget(yt_id: str) -> dict:
    return widget("video", {
        "youtube_url": f"https://www.youtube.com/watch?v={yt_id}",
        "show_image_overlay": "yes",
        "lightbox": "yes",
    })


def spacer(height: int = 40) -> dict:
    return widget("spacer", {"space": {"unit": "px", "size": height}})


# ============================================================
# COMPOSITIONS DE SECTIONS RICHES
# ============================================================
def hero_two_col(title: str, lead: str, cta_label: str, cta_url: str, image_id: int, dark: bool = True) -> dict:
    """Hero 2 colonnes : texte+CTA à gauche, photo à droite, fond dégradé teal."""
    h1 = heading(title, "h1", align="left", color=C["white"], font_size=48)
    p = text(f'<p style="font-size:18px;color:rgba(255,255,255,0.95);">{lead}</p>', align="left")
    btn = button(cta_label, cta_url, color_bg=C["white"], color_text=C["primary"], align="left")
    col_left = column([h1, spacer(16), p, spacer(24), btn], size=50)
    img = image_widget(image_id, align="center")
    col_right = column([img], size=50)
    return section(
        [col_left, col_right],
        structure="20",
        background_background="gradient",
        background_color=C["primary_dark"],
        background_color_b=C["primary"],
        background_gradient_angle={"unit": "deg", "size": 135},
        padding={"unit": "px", "top": "100", "right": "0", "bottom": "100", "left": "0", "isLinked": False},
    )


def page_header_simple(title: str, subtitle: str) -> dict:
    """Page header centré pour les pages secondaires."""
    return section(
        [column([
            heading(title, "h1", align="center", color=C["white"], font_size=44),
            spacer(12),
            text(f'<p style="text-align:center;color:rgba(255,255,255,0.92);max-width:680px;margin:0 auto;font-size:17px;">{subtitle}</p>', align="center"),
        ])],
        background_background="gradient",
        background_color=C["primary_dark"],
        background_color_b=C["primary"],
        background_gradient_angle={"unit": "deg", "size": 135},
        padding={"unit": "px", "top": "80", "right": "0", "bottom": "80", "left": "0", "isLinked": False},
    )


def stats_band(stats: list) -> dict:
    """Bande stats avec dégradé teal."""
    cols = []
    csize = 100 // len(stats)
    for s in stats:
        cols.append(column([
            heading(s["num"], "h2", align="center", color=C["accent"], font_size=44),
            text(f'<p style="text-align:center;color:rgba(255,255,255,0.9);font-size:15px;">{s["label"]}</p>', align="center"),
        ], size=csize))
    return section(
        cols,
        structure=str(len(stats) * 10),
        background_background="classic",
        background_color=C["primary_dark"],
        padding={"unit": "px", "top": "60", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
    )


def about_two_col(title: str, paragraphs: list, image_id: int, image_left: bool = False) -> dict:
    """Section about avec photo + texte (2 colonnes)."""
    txt_widgets = [heading(title, "h2", align="left", color=C["primary"], font_size=34), spacer(16)]
    for p in paragraphs:
        txt_widgets.append(text(f"<p>{p}</p>", align="left", color=C["text"]))
    col_text = column(txt_widgets, size=55)
    col_img = column([image_widget(image_id)], size=45)
    cols = [col_img, col_text] if image_left else [col_text, col_img]
    return section(cols, structure="20", padding={"unit": "px", "top": "80", "right": "0", "bottom": "80", "left": "0", "isLinked": False})


def cards_intro(title: str, intro: str, cards: list, bg_alt: bool = False) -> dict:
    """Section avec titre+intro centré, puis cards en 3 colonnes (image-box)."""
    intro_col = column([
        heading(title, "h2", align="center", color=C["primary"], font_size=34),
        spacer(12),
        text(f'<p style="text-align:center;max-width:640px;margin:0 auto;">{intro}</p>', align="center"),
        spacer(40),
    ])
    intro_section = section(
        [intro_col],
        padding={"unit": "px", "top": "60", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
        background_background="classic",
        background_color=C["surface_alt"] if bg_alt else C["white"],
    )

    cols = []
    csize = 100 // len(cards)
    for c in cards:
        cols.append(column([
            image_box(c["image_id"], c["title"], c["description"], c.get("link")),
        ], size=csize))
    cards_section = section(
        cols,
        structure=str(len(cards) * 10),
        padding={"unit": "px", "top": "0", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
        background_background="classic",
        background_color=C["surface_alt"] if bg_alt else C["white"],
    )
    return [intro_section, cards_section]


def testimonials_section(testimonials: list) -> list:
    """3 témoignages en 3 colonnes avec avatars."""
    intro_col = column([
        heading("Témoignages", "h2", align="center", color=C["primary"], font_size=34),
        spacer(12),
        text('<p style="text-align:center;max-width:640px;margin:0 auto;">Ils racontent leur expérience avec INJAZ.</p>', align="center"),
        spacer(40),
    ])
    intro_section = section(
        [intro_col],
        background_background="classic",
        background_color=C["white"],
        padding={"unit": "px", "top": "60", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
    )

    cols = []
    csize = 100 // len(testimonials)
    for t in testimonials:
        cols.append(column([testimonial(t["quote"], t["name"], t["role"], t["avatar_id"])], size=csize))
    test_section = section(
        cols,
        structure=str(len(testimonials) * 10),
        background_background="classic",
        background_color=C["white"],
        padding={"unit": "px", "top": "0", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
    )
    return [intro_section, test_section]


def partners_grid(logos_ids: list, cols_per_row: int = 6) -> dict:
    """Grille de logos partenaires (image widgets)."""
    intro_col = column([
        heading("Partenaires", "h2", align="center", color=C["primary"], font_size=34),
        spacer(12),
        text('<p style="text-align:center;max-width:640px;margin:0 auto;">Ils nous accompagnent dans notre mission.</p>', align="center"),
        spacer(40),
    ])
    intro_section = section(
        [intro_col],
        background_background="classic",
        background_color=C["surface_alt"],
        padding={"unit": "px", "top": "60", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
    )

    # Une seule section avec N colonnes
    csize = 100 // cols_per_row
    cols = []
    for lid in logos_ids:
        cols.append(column([image_widget(lid, size="thumbnail")], size=csize))
    logos_section = section(
        cols,
        structure=str(cols_per_row * 10),
        background_background="classic",
        background_color=C["surface_alt"],
        padding={"unit": "px", "top": "0", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
    )
    return [intro_section, logos_section]


def news_cards(news: list) -> list:
    """3 cards news avec image + titre + extrait + lien."""
    intro_col = column([
        heading("Dernières actualités", "h2", align="center", color=C["primary"], font_size=34),
        spacer(12),
        text('<p style="text-align:center;max-width:640px;margin:0 auto;">Suivez la vie d\'INJAZ.</p>', align="center"),
        spacer(40),
    ])
    intro_section = section(
        [intro_col],
        background_background="classic",
        background_color=C["white"],
        padding={"unit": "px", "top": "60", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
    )
    cols = []
    csize = 100 // len(news)
    for n in news:
        cols.append(column([image_box(n["image_id"], n["title"], n["excerpt"], n["link"])], size=csize))
    cards_section = section(
        cols,
        structure=str(len(news) * 10),
        background_background="classic",
        background_color=C["white"],
        padding={"unit": "px", "top": "0", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
    )
    return [intro_section, cards_section]


def video_section(yt_id: str, title: str, subtitle: str) -> dict:
    """Section vidéo YouTube avec texte à gauche, vidéo à droite."""
    left = column([
        heading(title, "h2", align="left", color=C["primary"], font_size=32),
        spacer(16),
        text(f'<p>{subtitle}</p>', align="left", color=C["text"]),
    ], size=40)
    right = column([video_widget(yt_id)], size=60)
    return section(
        [left, right],
        structure="20",
        padding={"unit": "px", "top": "60", "right": "0", "bottom": "60", "left": "0", "isLinked": False},
        background_background="classic",
        background_color=C["surface_alt"],
    )


def cta_band(title: str, sub: str, button_label: str = "Engagez-vous", button_url: str = "/sengager/") -> dict:
    btn = button(button_label, button_url, color_bg=C["white"], color_text=C["primary"])
    return section(
        [column([
            heading(title, "h2", align="center", color=C["white"], font_size=34),
            spacer(12),
            text(f'<p style="text-align:center;color:rgba(255,255,255,0.92);max-width:640px;margin:0 auto;">{sub}</p>', align="center"),
            spacer(24),
            btn,
        ])],
        background_background="gradient",
        background_color=C["primary_dark"],
        background_color_b=C["primary"],
        background_gradient_angle={"unit": "deg", "size": 135},
        padding={"unit": "px", "top": "80", "right": "0", "bottom": "80", "left": "0", "isLinked": False},
    )


# ============================================================
# COMPOSEURS DE PAGES — RICHES
# ============================================================
def page_accueil():
    blocks = []
    blocks.append(hero_two_col(
        "Donner à chaque jeune les moyens d'entreprendre sa propre réussite",
        "Nous formons les élèves et étudiants marocains à l'entrepreneuriat, à l'employabilité et à la littératie financière.",
        "Devenir bénévole", "/sengager/",
        image_id=16,
    ))
    blocks.append(stats_band([
        {"num": "250 000+", "label": "Jeunes formés"},
        {"num": "3 200", "label": "Bénévoles actifs"},
        {"num": "1 500", "label": "Établissements"},
        {"num": "120", "label": "Entreprises"},
    ]))
    blocks.append(about_two_col(
        "Notre mission",
        [
            "Au croisement de l'école et du monde professionnel, nous bâtissons des passerelles concrètes : modules en classe, mentorat par des cadres d'entreprise, compétitions de junior-entreprises et accompagnement post-bac.",
            "Notre conviction : exposés tôt à la réalité du travail et de l'initiative, les jeunes développent les bons réflexes pour construire un projet.",
        ],
        image_id=31, image_left=True,
    ))
    blocks.extend(cards_intro(
        "Nos programmes",
        "Trois plateformes pensées comme un continuum, du collège à l'insertion.",
        [
            {"image_id": 35, "title": "INJAZ Academy", "description": "Modules d'éveil entrepreneurial animés en classe par des cadres bénévoles.", "link": "/academy/"},
            {"image_id": 63, "title": "INJAZ Factory", "description": "Incubateur 6 mois pour porteurs de projet 18-30 ans.", "link": "/factory/"},
            {"image_id": 38, "title": "Cellule ministérielle", "description": "Partenariat-cadre avec le Ministère de l'Éducation Nationale.", "link": "/ministere/"},
        ],
        bg_alt=True,
    ))
    blocks.extend(testimonials_section([
        {"quote": "Avant l'atelier INJAZ, je n'avais jamais imaginé créer mon propre produit. Aujourd'hui je vends mes pièces en ligne.", "name": "Ancienne participante", "role": "Diplômée Company Program", "avatar_id": 96},
        {"quote": "Bénévole depuis quatre ans, je repars de chaque session avec plus d'énergie que je n'en ai apporté.", "name": "Bénévole d'entreprise", "role": "Cadre engagé", "avatar_id": 84},
        {"quote": "Le partenariat INJAZ change le climat de l'établissement. Les élèves se projettent plus loin, plus tôt.", "name": "Cheffe d'établissement", "role": "Lycée public partenaire", "avatar_id": 36},
    ]))
    blocks.extend(partners_grid(
        logos_ids=[66, 14, 56, 55, 59, 57, 37, 65, 70, 26, 77, 60],
        cols_per_row=6,
    ))
    blocks.append(video_section(
        "zy9VrC1qIQ0",
        "Découvrir INJAZ en mouvement",
        "Un format court qui résume la mission, les programmes et l'impact sur la jeunesse marocaine.",
    ))
    blocks.extend(news_cards([
        {"image_id": 9, "title": "Finale Company Program 2025", "excerpt": "Trois jours de pitchs intenses devant un jury d'investisseurs.", "link": "/news/company-program-finale-2025/"},
        {"image_id": 43, "title": "AG : feuille de route 2026-2028", "excerpt": "Cap sur 100 000 nouveaux jeunes accompagnés d'ici fin 2028.", "link": "/news/assemblee-generale-2026/"},
        {"image_id": 30, "title": "Rapport d'impact 2025", "excerpt": "Au-delà des indicateurs, une analyse qualitative indépendante.", "link": "/news/rapport-impact-2025/"},
    ]))
    blocks.append(cta_band(
        "Prêt à changer la trajectoire d'un jeune ?",
        "Que vous soyez entreprise, bénévole, enseignant ou ancien participant, votre engagement multiplie notre impact.",
    ))
    return blocks


def page_injaz_morocco():
    return [
        page_header_simple("INJAZ Al Maghrib", "Vingt années à connecter le monde de l'école et celui de l'entreprise pour la jeunesse marocaine."),
        about_two_col(
            "Notre mission",
            [
                "INJAZ Al Maghrib est une association à but non lucratif qui prépare la jeunesse marocaine à réussir dans une économie mondiale.",
                "Affiliée au réseau international Junior Achievement Worldwide, elle déploie des programmes d'éducation à l'entrepreneuriat, à l'employabilité et à la littératie financière.",
            ],
            image_id=31,
        ),
        about_two_col(
            "Comment nous travaillons",
            [
                "Notre modèle repose sur trois acteurs : enseignants, bénévoles d'entreprise et équipe permanente.",
                "Contenus alignés avec les référentiels de l'Éducation Nationale, en arabe et en français.",
            ],
            image_id=34, image_left=True,
        ),
        *cards_intro(
            "L'équipe",
            "Une équipe permanente resserrée, un conseil d'administration engagé, des centaines de bénévoles.",
            [
                {"image_id": 21, "title": "Direction générale", "description": "Stratégie & partenariats"},
                {"image_id": 24, "title": "Direction des programmes", "description": "Pédagogie & déploiement"},
                {"image_id": 23, "title": "Direction du développement", "description": "Fundraising & relations entreprises"},
                {"image_id": 17, "title": "Coordination régionale", "description": "Antennes régionales"},
            ],
            bg_alt=True,
        ),
    ]


def page_nos_programmes():
    return [
        page_header_simple("Nos Programmes", "Du collège à l'insertion professionnelle : trois plateformes pensées comme un continuum."),
        *cards_intro(
            "Nos plateformes",
            "Choisissez la porte d'entrée la plus adaptée à votre projet.",
            [
                {"image_id": 35, "title": "INJAZ Academy", "description": "Modules scolaires et universitaires animés en classe.", "link": "/academy/"},
                {"image_id": 63, "title": "INJAZ Factory", "description": "Incubateur 6 mois pour porteurs de projet 18-30 ans.", "link": "/factory/"},
                {"image_id": 38, "title": "Cellule ministérielle", "description": "Partenariat institutionnel avec le Ministère.", "link": "/ministere/"},
            ],
        ),
        *cards_intro(
            "Modules INJAZ Academy",
            "Six modules phares déclinés du collège à l'université.",
            [
                {"image_id": 28, "title": "It's My Business", "description": "Collège · premier contact avec l'entrepreneuriat.", "link": "/programmes/its-my-business/"},
                {"image_id": 9, "title": "Company Program", "description": "Lycée · créer une vraie mini-entreprise.", "link": "/programmes/company-program/"},
                {"image_id": 16, "title": "Job Shadow Day", "description": "1 journée immersive en entreprise.", "link": "/programmes/job-shadow-day/"},
            ],
            bg_alt=True,
        ),
        *cards_intro(
            "Suite des modules",
            "",
            [
                {"image_id": 33, "title": "Be a Banker", "description": "Université · littératie financière.", "link": "/programmes/be-a-banker/"},
                {"image_id": 79, "title": "Innovation Camp", "description": "Hackathon 24h sur défi entreprise.", "link": "/programmes/innovation-camp/"},
                {"image_id": 27, "title": "Career Success", "description": "Préparation à l'insertion pro.", "link": "/programmes/career-success/"},
            ],
        ),
    ]


def page_sengager():
    return [
        page_header_simple("S'engager avec INJAZ", "Donner du temps, du savoir ou des moyens. Trois à cinq heures par mois suffisent."),
        *cards_intro(
            "Trois manières de s'engager",
            "Particulier, entreprise ou donateur : chaque mode d'engagement a son impact.",
            [
                {"image_id": 27, "title": "Bénévolat", "description": "3-5h par mois pour animer en classe. Formé par nos équipes.", "link": "#benevole"},
                {"image_id": 32, "title": "Partenariat entreprise", "description": "Mobilisez vos collaborateurs et sponsorisez un programme.", "link": "#entreprise"},
                {"image_id": 31, "title": "Don", "description": "Chaque don finance des heures de programme et des bourses.", "link": "#don"},
            ],
            bg_alt=True,
        ),
        cta_band("Une demi-journée par mois suffit", "Cinq heures de votre temps peuvent transformer le destin d'une dizaine de jeunes."),
    ]


def page_bibliotheque():
    return [
        page_header_simple("Bibliothèque", "Rapports annuels, appels d'offres, supports pédagogiques, documents institutionnels."),
        about_two_col(
            "Nos rapports annuels",
            [
                "Rédigés en toute transparence, nos rapports annuels relatent notre activité, sa gestion, et permettent de faire le bilan de chaque année.",
                "Téléchargez les éditions 2019-2020, 2020-2021, 2021-2022 et plus récentes depuis cette page.",
            ],
            image_id=30, image_left=True,
        ),
        *cards_intro(
            "Documents officiels",
            "Statuts, conventions, chartes — tous les documents fondateurs.",
            [
                {"image_id": 48, "title": "Statuts de l'association", "description": "Document officiel constitutif."},
                {"image_id": 49, "title": "Convention Ministère", "description": "Convention-cadre signée en 2023."},
                {"image_id": 62, "title": "Charte graphique", "description": "Logo, palette, typographie."},
            ],
            bg_alt=True,
        ),
    ]


def page_contacts():
    return [
        page_header_simple("Contact", "Le siège national se trouve à Casablanca. Équipe permanente disponible du lundi au vendredi, 9h-18h."),
        about_two_col(
            "Nous contacter",
            [
                "<strong>Email général :</strong> injazmorocco@injaz-morocco.org",
                "<strong>Téléphone :</strong> +212 5 22 00 00 00",
                "<strong>Adresse :</strong> Casablanca, Maroc",
                "<strong>Horaires :</strong> Lun-Ven · 9h-18h",
            ],
            image_id=31,
        ),
        *cards_intro(
            "Antennes régionales",
            "Au plus près du terrain : nos coordinateurs régionaux.",
            [
                {"image_id": 21, "title": "Casablanca-Settat", "description": "Hub historique."},
                {"image_id": 24, "title": "Rabat-Salé-Kénitra", "description": "Coopérations institutionnelles."},
                {"image_id": 17, "title": "Marrakech-Safi", "description": "Programmes ruraux."},
            ],
            bg_alt=True,
        ),
    ]


def page_academy():
    return [
        hero_two_col("INJAZ Academy", "Notre plateforme scolaire et universitaire : programmes structurés animés en classe par des cadres bénévoles.",
                     "Découvrir les modules", "/nos-programmes/", image_id=35),
        about_two_col("Une démarche concrète",
                      [
                          "Six modules phares déclinés du collège à l'université, chacun co-animé par un enseignant et un cadre bénévole d'entreprise.",
                          "Contenus alignés avec les référentiels de l'Éducation Nationale et intégrables dans la progression annuelle.",
                      ],
                      image_id=28, image_left=True),
        *cards_intro("Les modules Academy", "Six programmes, six tranches d'âge.",
                     [
                         {"image_id": 28, "title": "It's My Business", "description": "Collège · 13-15 ans.", "link": "/programmes/its-my-business/"},
                         {"image_id": 9, "title": "Company Program", "description": "Lycée · 16-18 ans.", "link": "/programmes/company-program/"},
                         {"image_id": 33, "title": "Be a Banker", "description": "Université · littératie financière.", "link": "/programmes/be-a-banker/"},
                     ], bg_alt=True),
    ]


def page_factory():
    return [
        hero_two_col("INJAZ Factory", "Notre incubateur pour les 18-30 ans : 6 mois d'accompagnement intensif, du business model au premier client.",
                     "Candidater", "/factory/", image_id=63),
        about_two_col("De l'idée brute au premier client",
                      [
                          "INJAZ Factory accueille deux promotions par an, sélectionnées sur dossier et entretien.",
                          "Bootcamp d'idéation, mentorat individuel, ateliers techniques, Demo Day final devant investisseurs.",
                      ],
                      image_id=34),
        *cards_intro("Le parcours en 4 étapes", "Six mois rythmés par des phases successives.",
                     [
                         {"image_id": 28, "title": "Mois 1 : Idéation", "description": "Bootcamp + business model canvas + sélection."},
                         {"image_id": 33, "title": "Mois 2-3 : Construction", "description": "Étude marché, prototypage, premiers clients."},
                         {"image_id": 16, "title": "Mois 4-6 : Lancement", "description": "Mise sur marché, premier CA, Demo Day."},
                     ], bg_alt=True),
    ]


def page_ministere():
    return [
        page_header_simple("Cellule ministérielle", "Convention-cadre avec le Ministère de l'Éducation Nationale pour démultiplier la culture entrepreneuriale."),
        about_two_col("Un partenariat institutionnel",
                      [
                          "La convention signée en 2023 entre INJAZ Al Maghrib et le Ministère formalise une coopération qui existait depuis l'origine.",
                          "Elle permet l'intégration de nos modules au parcours d'orientation des lycées publics.",
                      ],
                      image_id=99, image_left=True),
        *cards_intro("Trois axes opérationnels", "Comment se déploie le partenariat.",
                     [
                         {"image_id": 35, "title": "Intégration cursus", "description": "Reconnaissance dans le parcours d'orientation."},
                         {"image_id": 17, "title": "Formation des cadres", "description": "Inspecteurs et chefs d'établissement sensibilisés."},
                         {"image_id": 57, "title": "Co-conception", "description": "Cellule mixte INJAZ-Ministère."},
                     ], bg_alt=True),
    ]


def page_partenaires():
    return [
        page_header_simple("Nos partenaires", "Entreprises, fondations, institutions et écoles partagent avec nous la conviction qu'investir dans la jeunesse, c'est investir dans le Maroc."),
        *partners_grid(logos_ids=[66, 14, 56, 55, 59, 57, 37, 65, 70, 26, 77, 60], cols_per_row=6),
        *cards_intro(
            "Trois manières de devenir partenaire",
            "Engagement humain, financier ou institutionnel.",
            [
                {"image_id": 27, "title": "Engagement humain", "description": "Mobiliser vos collaborateurs en bénévolat.", "link": "/sengager/"},
                {"image_id": 31, "title": "Engagement financier", "description": "Sponsoriser un programme ou une région."},
                {"image_id": 99, "title": "Engagement institutionnel", "description": "Co-construire un dispositif sur mesure."},
            ],
        ),
    ]


def page_medias():
    return [
        page_header_simple("Médias", "Plongez dans l'ambiance des compétitions, ateliers et événements INJAZ à travers le Royaume."),
        video_section("zy9VrC1qIQ0", "Film institutionnel INJAZ Al Maghrib",
                      "Un format court qui résume notre mission, nos programmes et l'impact sur la jeunesse marocaine."),
        *cards_intro("Moments marquants", "Les temps forts de l'année en images.",
                     [
                         {"image_id": 9, "title": "Finale Company Program 2025", "description": "Trois jours de pitchs à Marrakech.", "link": "/news/company-program-finale-2025/"},
                         {"image_id": 43, "title": "Assemblée générale", "description": "Adoption de la feuille de route 2026-2028.", "link": "/news/assemblee-generale-2026/"},
                         {"image_id": 48, "title": "Lancement Factory Oujda", "description": "Nouveau pôle régional à l'Oriental.", "link": "/news/factory-oujda-printemps/"},
                     ], bg_alt=True),
    ]


def page_boutique():
    return [
        page_header_simple("Boutique solidaire", "Chaque achat soutient une junior-entreprise INJAZ."),
        about_two_col("Les créations de nos junior-entreprises",
                      [
                          "Les produits proposés ici sont réalisés par les équipes du Company Program — de vraies mini-entreprises créées et gérées par des lycéens marocains.",
                          "Acheter, c'est valider concrètement leur travail et leur permettre d'apprendre logistique, vente et service client.",
                      ],
                      image_id=33),
    ]


def page_mentions():
    return [
        page_header_simple("Mentions légales", "Informations éditoriales et hébergement."),
        about_two_col("Éditeur du site",
                      [
                          "Le présent site est édité par INJAZ Al Maghrib, association à but non lucratif de droit marocain.",
                          "Siège social : Casablanca, Maroc.",
                          "Directeur de la publication : la Présidence d'INJAZ Al Maghrib.",
                      ],
                      image_id=31, image_left=True),
    ]


def page_privacy():
    return [
        page_header_simple("Politique de confidentialité", "Comment nous collectons, utilisons et protégeons vos données personnelles."),
        about_two_col("Vos droits",
                      [
                          "Conformément au RGPD et à la loi marocaine 09-08, vous disposez d'un droit d'accès, de rectification, de suppression et de portabilité de vos données.",
                          "Aucune donnée n'est transmise à des tiers commerciaux. Nous n'utilisons pas de trackers publicitaires.",
                          "Pour exercer vos droits : privacy@injaz-morocco.org",
                      ],
                      image_id=27),
    ]


# ============================================================
# CPT detail : news + programmes
# ============================================================
def detail_page(title: str, lead: str, image_id: int, paragraphs: list, related_title: str = None) -> list:
    return [
        page_header_simple(title, lead),
        about_two_col("À propos", paragraphs[:2], image_id=image_id, image_left=True),
        about_two_col("Pour aller plus loin", paragraphs[2:] if len(paragraphs) > 2 else ["Plus de contenus à venir."], image_id=image_id),
    ]


# ============================================================
# INJECTION
# ============================================================
def wp(*args, capture: bool = True) -> str:
    cmd = ["docker", "exec", "injaz_wp_cli", "wp"] + list(args) + ["--path=/var/www/html"]
    if capture:
        return subprocess.check_output(cmd, text=True).strip()
    subprocess.run(cmd, check=True)
    return ""


def get_id(slug: str, post_type: str = "page") -> int:
    out = wp("post", "list", f"--post_type={post_type}", f"--name={slug}", "--field=ID")
    return int(out) if out else 0


def inject(post_id: int, elements: list) -> None:
    data = json.dumps(elements, ensure_ascii=False)
    path = f"/tmp/el_{post_id}.json"
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)
    subprocess.run(["docker", "cp", path, f"injaz_wp_cli:{path}"], check=True)
    subprocess.run([
        "docker", "exec", "injaz_wp_cli", "sh", "-c",
        f"wp post meta update {post_id} _elementor_data \"$(cat {path})\" --path=/var/www/html"
    ], check=False)
    wp("post", "meta", "update", str(post_id), "_elementor_edit_mode", "builder")
    wp("post", "meta", "update", str(post_id), "_elementor_template_type", "wp-page")
    wp("post", "meta", "update", str(post_id), "_elementor_version", "3.27.0")
    # Set featured image si possible (pour les CPT detail)
    # (skip: requires media ID per page — covered by builder context)


PAGES = {
    "accueil": page_accueil, "injaz-morocco": page_injaz_morocco,
    "nos-programmes": page_nos_programmes, "sengager": page_sengager,
    "bibliotheque": page_bibliotheque, "contacts": page_contacts,
    "academy": page_academy, "factory": page_factory,
    "ministere": page_ministere, "partenaires": page_partenaires,
    "medias": page_medias, "boutique": page_boutique,
    "mentions-legales": page_mentions, "politique-confidentialite": page_privacy,
}

NEWS_DATA = [
    ("company-program-finale-2025", "La finale nationale du Company Program", "Trois jours de pitchs.", 9,
     ["Le Company Program est notre programme phare en lycée.", "Vingt-trois junior-entreprises ont défendu leurs projets.", "Diversité des secteurs représentés."]),
    ("assemblee-generale-2026", "Assemblée générale ordinaire", "Feuille de route adoptée.", 43,
     ["La gouvernance d'INJAZ a adopté à l'unanimité la feuille de route 2026-2028.", "Cap sur 100 000 nouveaux jeunes accompagnés.", "Effort renforcé sur les zones rurales."]),
    ("yec-caire-2025", "Les juniors marocains au Caire", "YEC 2025.", 30,
     ["L'édition 2025 de la YEC a rassemblé 15 pays.", "Deux équipes marocaines distinguées.", "Expérience formatrice pour les jeunes."]),
    ("factory-oujda-printemps", "Lancement Factory Oujda", "Pôle régional ouvert.", 48,
     ["INJAZ Factory s'étend à l'Oriental.", "Vingt porteurs de projet sélectionnés.", "Bonne route à cette nouvelle promotion."]),
    ("partenariat-secteur-agricole", "Protocole secteur agricole", "Programme rural.", 45,
     ["Protocole d'accord triennal signé.", "Programme dédié aux jeunes ruraux.", "Trois régions pilotes."]),
    ("portraits-benevoles", "Portraits de bénévoles", "Trois témoignages.", 62,
     ["Trois bénévoles racontent.", "Karim, Sanaa et Youssef.", "Le bénévolat au cœur du modèle INJAZ."]),
    ("innovation-camp-mobilite", "Innovation Camp mobilité", "24h pour repenser la mobilité urbaine.", 49,
     ["Cent étudiants, six équipes finalistes.", "Défi soumis par une grande entreprise du transport.", "Accompagnement post-événement."]),
    ("rapport-impact-2025", "Rapport d'impact 2025", "Analyse qualitative.", 44,
     ["Rapport en ligne.", "Travail avec un cabinet d'évaluation indépendant.", "250 000 jeunes accompagnés depuis 2007."]),
    ("reunion-alumni-2026", "Réunion alumni 2026", "400 anciens rassemblés.", 31,
     ["Pour la 3e année consécutive, 400 alumni à Casablanca.", "Témoignages, panels, networking.", "Prochaine édition à Marrakech."]),
]

PROGS_DATA = [
    ("company-program", "Company Program", "Lycée · créer une vraie mini-entreprise sur 1 an.", 9,
     ["Programme phare d'INJAZ.", "Équipe de 15-20 lycéens crée une mini-entreprise.", "Compétitions régionales puis nationales."]),
    ("its-my-business", "It's My Business", "Collège · premier contact avec l'entrepreneuriat.", 28,
     ["Porte d'entrée pour les collégiens.", "6-8 séances animées par un bénévole.", "Aligné avec le parcours d'orientation."]),
    ("job-shadow-day", "Job Shadow Day", "1 journée immersive en entreprise.", 16,
     ["Format court mais puissant.", "Un jeune passe une journée aux côtés d'un professionnel.", "Plusieurs centaines de volontaires mobilisés chaque année."]),
    ("be-a-banker", "Be a Banker", "Université · littératie financière.", 33,
     ["Module de 8-10 séances.", "Animé en partenariat avec des cadres bancaires.", "Contenus pratiques : budget, épargne, crédit."]),
    ("innovation-camp", "Innovation Camp", "Hackathon 24h sur défi entreprise.", 79,
     ["Format intense sur 24h.", "Équipes mixtes inter-filières.", "Plusieurs Camps ont débouché sur des startups."]),
    ("career-success", "Career Success", "Préparation à l'insertion professionnelle.", 27,
     ["Module de 6 séances.", "CV, lettre de motivation, entretien, posture.", "Simulation de recrutement finale avec un bénévole."]),
]


def main():
    print("===== ELEMENTOR v2 — pages riches avec images réelles =====")
    for slug, builder in PAGES.items():
        pid = get_id(slug)
        if not pid:
            print(f"  SKIP page/{slug}")
            continue
        elements = builder()
        inject(pid, elements)
        print(f"  ✓ page/{slug} (ID {pid}) — {len(elements)} sections")

    for slug, title, lead, img_id, paragraphs in NEWS_DATA:
        pid = get_id(slug, "injaz_news")
        if not pid:
            print(f"  SKIP news/{slug}")
            continue
        elements = detail_page(title, lead, img_id, paragraphs)
        inject(pid, elements)
        # Set featured image
        wp("post", "meta", "update", str(pid), "_thumbnail_id", str(img_id))
        print(f"  ✓ news/{slug} (ID {pid})")

    for slug, title, lead, img_id, paragraphs in PROGS_DATA:
        pid = get_id(slug, "injaz_programme")
        if not pid:
            print(f"  SKIP programmes/{slug}")
            continue
        elements = detail_page(title, lead, img_id, paragraphs)
        inject(pid, elements)
        wp("post", "meta", "update", str(pid), "_thumbnail_id", str(img_id))
        print(f"  ✓ programmes/{slug} (ID {pid})")

    print("\n===== TERMINE =====")


if __name__ == "__main__":
    main()
