#!/usr/bin/env python3
"""Remplace les href='#' des cards par les liens vers les pages détail générées,
en matchant via un mot-clé du titre."""
import re
import os

BASE = "/home/adil/injaz/site"

# Mapping mot-clé (présent dans le titre de la card) -> URL cible
NEWS_KEYWORDS = [
    ("Company Program révèle", "/news/company-program-finale-2025.html"),
    ("Assemblée générale", "/news/assemblee-generale-2026.html"),
    ("Youth Entrepreneurship Celebration", "/news/yec-caire-2025.html"),
    ("YEC du Caire", "/news/yec-caire-2025.html"),
    ("Factory à Oujda", "/news/factory-oujda-printemps.html"),
    ("secteur agricole", "/news/partenariat-secteur-agricole.html"),
    ("Portraits", "/news/portraits-benevoles.html"),
    ("Innovation Camp universitaire", "/news/innovation-camp-mobilite.html"),
    ("Rapport d'impact", "/news/rapport-impact-2025.html"),
    ("Réunion annuelle des anciens", "/news/reunion-alumni-2026.html"),
]

PROGRAMME_KEYWORDS = [
    ("It's My Business", "/programmes/its-my-business.html"),
    ("Company Program", "/programmes/company-program.html"),
    ("Job Shadow Day", "/programmes/job-shadow-day.html"),
    ("Be a Banker", "/programmes/be-a-banker.html"),
    ("Innovation Camp", "/programmes/innovation-camp.html"),
    ("Career Success", "/programmes/career-success.html"),
]


def link_cards(filepath, card_class, keywords):
    """Pour chaque card de classe `card_class` dans le fichier, remplace les href='#'
    par l'URL associée si le titre matche un keyword."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Pattern qui capture une card entière (depuis <article class="card_class"...> jusqu'à </article>)
    card_re = re.compile(
        r'(<article class="' + card_class + r'"[^>]*>)(.*?)(</article>)',
        re.DOTALL
    )

    changes = [0]

    def replace_card(match):
        opening, body, closing = match.group(1), match.group(2), match.group(3)
        # Cherche un keyword dans le body
        target = None
        for kw, url in keywords:
            if kw in body:
                target = url
                break
        if target:
            # Remplace tous les href="#" dans cette card par target
            new_body = body.replace('href="#"', 'href="' + target + '"')
            if new_body != body:
                changes[0] += 1
                return opening + new_body + closing
        return match.group(0)

    new_content = card_re.sub(replace_card, content)

    if new_content != content:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("  {0} cards mises à jour dans {1}".format(changes[0], os.path.basename(filepath)))
    else:
        print("  Aucune modif dans {0}".format(os.path.basename(filepath)))


def main():
    link_cards(BASE + "/news.html", "news-card", NEWS_KEYWORDS)
    link_cards(BASE + "/index.html", "news-card", NEWS_KEYWORDS)
    link_cards(BASE + "/academy.html", "programme-card", PROGRAMME_KEYWORDS)
    link_cards(BASE + "/programmes.html", "programme-card", PROGRAMME_KEYWORDS)
    print("--- DONE ---")


if __name__ == "__main__":
    main()
