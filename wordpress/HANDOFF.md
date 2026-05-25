# INJAZ WordPress — Handoff

## Accès

**URL locale (depuis la VM)** : http://127.0.0.1:8091/
**URL admin** : http://127.0.0.1:8091/wp-admin/
**URL publique** (après route Cloudflare) : https://injaz-wp.noschoixpourvous.com/

**Compte admin :**
- Utilisateur : `adil_injaz`
- Mot de passe : voir `/home/adil/injaz/wordpress/.env` sur la VM
- Email : tsouli.kamal.adil@gmail.com

## Stack technique

| Composant | Version | Container | Port |
|---|---|---|---|
| WordPress | 6.x | `injaz_wp` (wordpress:php8.3-apache) | 8091 (bind local) |
| MariaDB | 11 | `injaz_wp_db` | 3306 (interne) |
| WP-CLI | latest | `injaz_wp_cli` | — |

Dossier projet : `/home/adil/injaz/wordpress/`

## Thème & plugins actifs

**Thème :** `injaz-child` (extend Hello Elementor) — palette teal `#0F766E`, color bar signature, security headers, XML-RPC désactivé.

**Plugins actifs :**
- **Elementor** (free) — page builder
- **Polylang** — i18n FR/EN/AR
- **Yoast SEO** — meta, sitemap, breadcrumbs
- **Complianz GDPR/CCPA** — bandeau cookies + politique
- **Matomo Analytics** — tracking self-hosted (à connecter à matomo.noschoixpourvous.com)
- **Wordfence Security** — firewall + scan malware
- **Limit Login Attempts Reloaded** — brute force protection
- **WP Accessibility** — corrections a11y auto
- **INJAZ CPT** (custom) — post types `injaz_news` + `injaz_programme`

## Contenus importés

- **14 pages** : Accueil, INJAZ Morocco, Nos Programmes, S'engager, Bibliothèque, Contacts, INJAZ Academy, INJAZ Factory, Cellule ministérielle, Partenaires, Médias, Boutique, Mentions légales, Politique de confidentialité
- **9 actualités** (CPT `injaz_news`) : sur `/news/{slug}/`
- **6 programmes** (CPT `injaz_programme`) : sur `/programmes/{slug}/`
- **79 médias** (photos, logos, vidéos GIF) dans la médiathèque
- **Menu principal** : INJAZ Morocco · Nos Programmes · S'engager · Bibliothèque · Contacts

Tous les contenus ont des textes **placeholder rédigés génériquement** — à enrichir avec les vrais contenus officiels.

## Ce qu'il reste à faire (Elementor — manuel)

1. **Design des pages avec Elementor** — chaque page actuelle a juste un paragraphe placeholder. Tu ouvres chaque page → **Modifier avec Elementor** → tu construis les sections (hero, programmes, témoignages, etc.) avec les widgets. Mon CSS du thème enfant donne déjà la palette + boutons + cards stylés, donc tu n'as qu'à dropper les widgets et le style se fera.
2. **Header / Footer** — Hello Elementor utilise les locations standards. Pour designer ton propre header/footer, Elementor Pro est requis (Theme Builder). En gratuit, tu peux utiliser un widget tiers comme **Hello Plus** ou customiser via `functions.php`.
3. **Featured images** — chaque post (news, programme, page) doit recevoir son image à la une depuis la médiathèque (clic sur post → Image mise en avant à droite).
4. **Configurer Polylang** : Réglages → Langues → ajouter EN et AR, puis dupliquer chaque post dans les autres langues.
5. **Configurer Matomo** : Matomo Analytics (menu plugin) → Settings → "Connect to existing Matomo" → URL `https://matomo.noschoixpourvous.com/` + token API (à créer dans matomo dashboard).
6. **Configurer Complianz** : lance l'assistant → renseigne entité juridique, finalités cookies, transferts hors UE → génère la politique automatiquement.
7. **Configurer Yoast** : Réglages généraux, ouvre les paramètres pour chaque page (méta description, OG image).
8. **Wordfence** : premier scan, configurer la 2FA pour le compte admin.

## Sécurité déjà en place

- `wp-config.php` : `DISALLOW_FILE_EDIT`, `FORCE_SSL_ADMIN`, `WP_DEBUG=false`
- Headers HTTP : `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy` (depuis thème enfant)
- XML-RPC désactivé
- Version WP cachée (`wp_generator` filter)
- Préfixe DB custom (`injaz_`) au lieu de `wp_` (anti-injection automatique)
- Limit Login Attempts actif (lockout après échecs)
- Wordfence firewall actif
- Réseau Docker isolé (DB pas exposée hors du compose)
- Port WP bind uniquement sur 127.0.0.1 (jamais exposé direct hors VM)

## Routage Cloudflare

Pour rendre le site accessible publiquement sur `injaz-wp.noschoixpourvous.com` :

1. Dashboard Cloudflare Zero Trust → ton tunnel `58e334be...` → Public Hostnames → Add
2. Subdomain : `injaz-wp`
3. Domain : `noschoixpourvous.com`
4. Type : HTTP
5. URL : `127.0.0.1:8091`
6. Save

Le CNAME DNS sera créé automatiquement.

Quand WP est prêt à remplacer le site statique, il suffit de changer l'entrée `injazmorocco.noschoixpourvous.com` pour pointer sur `127.0.0.1:8091` au lieu de `8090`.

## Commandes utiles

```bash
# SSH vers VM
ssh confia-vm

# Logs WordPress
cd /home/adil/injaz/wordpress
docker compose logs -f wp

# Console WP-CLI
docker compose exec wpcli sh
wp plugin list
wp user list
wp option get siteurl

# Sauvegarde DB
docker compose exec wp_db sh -c 'mariadb-dump -u root -p$MARIADB_ROOT_PASSWORD injaz_wp' > backup-$(date +%Y%m%d).sql

# Restart
docker compose restart

# Stop / Start
docker compose down
docker compose up -d
```

## Migration depuis le site statique actuel

Le site statique reste live sur port 8090 (et `injazmorocco.noschoixpourvous.com` via CF). WordPress tourne en parallèle sur 8091. Quand WP est validé :

1. Tester WP sur `injaz-wp.noschoixpourvous.com`
2. Quand prêt : changer dans CF dashboard l'entrée `injazmorocco.noschoixpourvous.com` pour pointer sur `127.0.0.1:8091`
3. Rollback en 1 clic en remettant `8090`

Le site statique reste accessible directement (port 8090) en backup.
