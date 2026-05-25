#!/usr/bin/env python3
"""
Builder Elementor v3 : embarque le HTML du site statique dans un widget Elementor "html".
Rendu strictement identique au site statique. Éditable via Elementor (HTML widget).
"""
import json
import re
import secrets
import subprocess
from pathlib import Path

STATIC_DIR = "/home/adil/injaz/site"

# ============================================================
# MAPPING URLs : static -> WP
# ============================================================
PAGE_MAP = {
    "/index.html": "/",
    "/about.html": "/injaz-morocco/",
    "/academy.html": "/academy/",
    "/factory.html": "/factory/",
    "/ministere.html": "/ministere/",
    "/partenaires.html": "/partenaires/",
    "/engage.html": "/sengager/",
    "/news.html": "/news/",
    "/media.html": "/medias/",
    "/contacts.html": "/contacts/",
    "/shop.html": "/boutique/",
    "/programmes.html": "/nos-programmes/",
    "/bibliotheque.html": "/bibliotheque/",
    "/404.html": "/",
}


def rewrite_urls(html: str) -> str:
    # 1) Liens entre pages : /about.html -> /injaz-morocco/, etc.
    for old, new in PAGE_MAP.items():
        # href="/about.html" et action="/about.html"
        html = re.sub(
            r'(href|action)="' + re.escape(old) + r'(\?[^"#]*)?(#[^"]*)?"',
            lambda m: f'{m.group(1)}="{new}{m.group(2) or ""}{m.group(3) or ""}"',
            html,
        )

    # 2) Liens news/programmes : /news/{slug}.html -> /news/{slug}/
    html = re.sub(r'href="/news/([^"./]+)\.html(#[^"]*)?"', r'href="/news/\1/\2"', html)
    html = re.sub(r'href="/programmes/([^"./]+)\.html(#[^"]*)?"', r'href="/programmes/\1/\2"', html)

    # 3) Images : /img/foo.ext -> /wp-content/uploads/2026/05/foo.ext
    #    (couvre src="/img/...", background-image: url("/img/..."), etc.)
    html = html.replace('"/img/', '"/wp-content/uploads/2026/05/')
    html = html.replace("'/img/", "'/wp-content/uploads/2026/05/")
    html = html.replace("(/img/", "(/wp-content/uploads/2026/05/")
    html = html.replace(" /img/", " /wp-content/uploads/2026/05/")

    # 4) CSS/JS : déjà chargés par le thème enfant, donc on retire les <link>/<script> qui dupliquent
    html = re.sub(r'<link[^>]+href="[^"]*style\.css[^"]*"[^>]*>', '', html)
    html = re.sub(r'<script[^>]+src="[^"]*main\.js[^"]*"[^>]*></script>', '', html)

    return html


def extract_body(html: str) -> str | None:
    """Extrait le contenu entre les SSI includes header et footer."""
    start = '<!--#include virtual="/partials/header.html" -->'
    end = '<!--#include virtual="/partials/footer.html" -->'
    s = html.find(start)
    e = html.find(end)
    if s == -1 or e == -1:
        return None
    body = html[s + len(start):e].strip()
    # Retire le <script> 'active page' éventuel en début
    body = re.sub(r'^<script>[^<]*</script>\s*', '', body)
    return body


# ============================================================
# ELEMENTOR JSON
# ============================================================
def uid() -> str:
    return secrets.token_hex(4)[:7]


def make_elementor_html(html: str) -> list:
    """Une section, une colonne 100%, un widget HTML."""
    return [{
        "id": uid(),
        "elType": "section",
        "settings": {
            "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
            "content_width": {"unit": "px", "size": 1140},
            "gap": "no",
            "structure": "10",
        },
        "elements": [{
            "id": uid(),
            "elType": "column",
            "settings": {"_column_size": 100, "_inline_size": None},
            "elements": [{
                "id": uid(),
                "elType": "widget",
                "widgetType": "html",
                "settings": {"html": html},
                "elements": [],
            }],
            "isInner": False,
        }],
        "isInner": False,
    }]


# ============================================================
# WP-CLI INJECTION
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


def inject(post_id: int, html: str) -> None:
    elements = make_elementor_html(html)
    data = json.dumps(elements, ensure_ascii=False)
    path = f"/tmp/el_{post_id}.json"
    Path(path).write_text(data, encoding="utf-8")
    subprocess.run(["docker", "cp", path, f"injaz_wp_cli:{path}"], check=True)
    subprocess.run([
        "docker", "exec", "injaz_wp_cli", "sh", "-c",
        f"wp post meta update {post_id} _elementor_data \"$(cat {path})\" --path=/var/www/html"
    ], check=False)
    wp("post", "meta", "update", str(post_id), "_elementor_edit_mode", "builder")
    wp("post", "meta", "update", str(post_id), "_elementor_template_type", "wp-page")
    wp("post", "meta", "update", str(post_id), "_elementor_version", "3.27.0")
    # IMPORTANT : on n'utilise PAS elementor_canvas pour garder le header/footer du thème
    # Si présent par erreur, on le supprime
    subprocess.run([
        "docker", "exec", "injaz_wp_cli", "wp", "post", "meta", "delete",
        str(post_id), "_wp_page_template", "--path=/var/www/html"
    ], check=False, capture_output=True)


PAGE_TO_FILE = {
    "accueil": "index.html",
    "injaz-morocco": "about.html",
    "nos-programmes": "programmes.html",
    "sengager": "engage.html",
    "bibliotheque": "bibliotheque.html",
    "contacts": "contacts.html",
    "academy": "academy.html",
    "factory": "factory.html",
    "ministere": "ministere.html",
    "partenaires": "partenaires.html",
    "medias": "media.html",
    "boutique": "shop.html",
}


def process_file(slug: str, file_path: Path, post_type: str = "page") -> bool:
    if not file_path.exists():
        print(f"  SKIP {slug} (fichier introuvable: {file_path})")
        return False
    content = file_path.read_text(encoding="utf-8")
    body = extract_body(content)
    if not body:
        print(f"  SKIP {slug} (extraction body impossible)")
        return False
    body = rewrite_urls(body)
    pid = get_id(slug, post_type)
    if not pid:
        print(f"  SKIP {slug} (post WP introuvable)")
        return False
    inject(pid, body)
    print(f"  ✓ {post_type}/{slug} (ID {pid}) — {len(body)} chars")
    return True


def main():
    print("===== INJECTION HTML EMBED DANS ELEMENTOR =====")

    # Pages principales
    for slug, fname in PAGE_TO_FILE.items():
        process_file(slug, Path(f"{STATIC_DIR}/{fname}"), "page")

    # News
    news_dir = Path(f"{STATIC_DIR}/news")
    if news_dir.exists():
        for f in sorted(news_dir.glob("*.html")):
            process_file(f.stem, f, "injaz_news")

    # Programmes
    progs_dir = Path(f"{STATIC_DIR}/programmes")
    if progs_dir.exists():
        for f in sorted(progs_dir.glob("*.html")):
            process_file(f.stem, f, "injaz_programme")

    print("\n===== TERMINE =====")
    print("Toutes les pages embarquent maintenant le HTML statique en widget Elementor.")
    print("Rendu = identique au site statique. Editable via le widget HTML dans Elementor.")


if __name__ == "__main__":
    main()
