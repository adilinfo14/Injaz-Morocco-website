# INJAZ Al Maghrib — Refonte site web

Refonte complète du site institutionnel d'INJAZ Al Maghrib. Deux versions sont conservées en parallèle :

- **Site statique HTML/CSS/JS** dans `site/` (servi par nginx Docker, port 8090)
- **Site WordPress + Elementor** dans `wordpress/` (port 8091, en prod via Cloudflare Tunnel)

## Structure du repo

```
.
├── site/                   # Site statique (source de vérité du design)
│   ├── index.html
│   ├── about.html, programmes.html, ...
│   ├── news/{slug}.html
│   ├── programmes/{slug}.html
│   ├── css/style.css       # Design system complet
│   ├── js/main.js          # Interactions (header scroll, modal vidéo, menu mobile, i18n)
│   ├── img/                # Médias (logos, photos, vidéos)
│   └── partials/header.html, footer.html  (SSI nginx)
│
├── wordpress/              # Stack WordPress Docker
│   ├── docker-compose.yml  # MariaDB + WP + WP-CLI
│   ├── themes/injaz-child/ # Thème enfant Hello Elementor
│   │   ├── style.css, static-styles.css (sync depuis site/css/)
│   │   ├── header.php, footer.php, page.php
│   │   ├── functions.php   # Body class filter, GTranslate hook, etc.
│   │   ├── archive-injaz_news.php
│   │   └── img/            # Logos SVG + favicon
│   ├── plugins/injaz-cpt/  # CPT injaz_news + injaz_programme
│   ├── elementor_html_embed.py  # Builder : embed HTML statique dans widgets Elementor
│   └── HANDOFF.md          # Documentation accès + procédures
│
├── docker-compose.yml      # Site statique (nginx + bind mounts)
├── nginx.conf              # Config nginx (SSI activé, no-cache pour CSS/JS)
├── deploy_injaz_cloudflare.sh  # Script déploiement Cloudflare Tunnel
├── generate_details.py     # Génération initiale pages détail (news + programmes)
└── link_cards.py           # Connexion cards → pages détail
```

## Stack technique

- **Frontend** : HTML5 + CSS3 custom (palette teal `#0F766E` + accent ambré `#D97706`) + JS vanilla
- **Typo** : Montserrat (Google Fonts), fallback Roboto
- **CMS** : WordPress 6.x + Elementor (gratuit)
- **Thème** : Hello Elementor + thème enfant `injaz-child`
- **DB** : MariaDB 11
- **Reverse proxy** : Cloudflare Tunnel (remote-managed)
- **Hébergement** : VM Ubuntu (192.168.0.18)

## Plugins WordPress actifs

- **Elementor** — page builder
- **Complianz GDPR/CCPA** — bandeau cookies RGPD
- **Matomo Analytics** — tracking auto-hébergé
- **Wordfence Security** — firewall + scan malware
- **Limit Login Attempts Reloaded** — brute force protection
- **WP Accessibility** — corrections a11y
- **Yoast SEO** — meta + sitemap + breadcrumbs
- **INJAZ CPT** (custom) — `injaz_news` + `injaz_programme`

## URLs

- **Production** : https://injazmorocco.noschoixpourvous.com
- **Admin WP** : https://injazmorocco.noschoixpourvous.com/wp-admin
- **Statique (backup local)** : http://192.168.0.18:8090

## Déploiement

### Site statique
Bind mount `site/` dans le container nginx — modif fichier = rechargement immédiat.

### WordPress
1. Éditer `site/` localement
2. `scp` vers la VM (`scp site/css/style.css confia-vm:/home/adil/injaz/site/css/`)
3. Sync vers le thème WP (`cp /home/adil/injaz/site/css/style.css /home/adil/injaz/wordpress/themes/injaz-child/static-styles.css`)
4. Rebuild Elementor data : `python3 /home/adil/injaz/wordpress/elementor_html_embed.py`
5. Flush cache : `wp elementor flush-css && wp cache flush`

Documentation détaillée dans `wordpress/HANDOFF.md`.

## Identité visuelle

Palette refondue (charte INJAZ Al Maghrib teal/turquoise) :

| Token | Hex | Usage |
|---|---|---|
| primary | `#0F766E` | CTA, accents principaux |
| primary-dark | `#134E4A` | Hovers, page headers |
| secondary | `#14B8A6` | Accents lumineux |
| accent | `#D97706` | Highlights éditoriaux (ambré) |
| bg | `#FAF7F2` | Fond crème chaud |

Logo : reconstruction SVG du triangle facetté INJAZ Al Maghrib en deux teints de teal.
