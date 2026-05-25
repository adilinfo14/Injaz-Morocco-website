#!/usr/bin/env python3
"""Convertit les pages page-header → page-banner avec background image."""
import re

MAPPING = {
    "partenaires.html": {
        "img": "/img/injaz-youth.jpg",
        "eyebrow": "PARTENAIRES",
        "h1": "Ils s’engagent à nos côtés",
        "lead": "Plus de 120 entreprises, fondations et institutions soutiennent INJAZ Al Maghrib.",
    },
    "media.html": {
        "img": "/img/INJAZ-Morocco-youth-2.jpg",
        "eyebrow": "MÉDIAS",
        "h1": "L’ambiance de nos programmes en images",
        "lead": "Compétitions, ateliers, événements à travers le Royaume.",
    },
    "shop.html": {
        "img": "/img/injaz-rapport.jpg",
        "eyebrow": "BOUTIQUE SOLIDAIRE",
        "h1": "Soutenez nos junior-entreprises",
        "lead": "Chaque achat finance l’accompagnement de la prochaine génération.",
    },
}


def main():
    for fname, cfg in MAPPING.items():
        path = "/home/adil/injaz/site/" + fname
        try:
            with open(path, encoding="utf-8") as f:
                c = f.read()
        except FileNotFoundError:
            print(f"MISS {fname}")
            continue

        new_block = (
            f"<section class=\"page-banner\" style=\"background-image: url('{cfg['img']}');\">\n"
            f"  <div class=\"container-wide\">\n"
            f"    <span class=\"banner-eyebrow\">{cfg['eyebrow']}</span>\n"
            f"    <h1>{cfg['h1']}</h1>\n"
            f"    <p class=\"banner-lead\">{cfg['lead']}</p>\n"
            f"  </div>\n"
            f"</section>"
        )

        c2 = re.sub(
            r"<section class=\"page-header\"[^>]*>.*?</section>",
            new_block,
            c, count=1, flags=re.DOTALL,
        )

        if c2 != c:
            with open(path, "w", encoding="utf-8") as f:
                f.write(c2)
            print(f"OK {fname}")
        else:
            print(f"SKIP {fname}")


if __name__ == "__main__":
    main()
