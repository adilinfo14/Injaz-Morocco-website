#!/usr/bin/env bash
# Déploiement injazmorocco.noschoixpourvous.com via Cloudflare Tunnel existant
# Usage : bash deploy_injaz_cloudflare.sh
# Doit être lancé sur la VM en tant qu'utilisateur adil (sudo demandé une fois).

set -euo pipefail

HOSTNAME="injazmorocco.noschoixpourvous.com"
TUNNEL_ID="58e334be-576f-46ba-b047-14661e829f56"
ORIGIN="http://127.0.0.1:8090"
CONFIG="/etc/cloudflared/config.yml"
BACKUP="/etc/cloudflared/config.yml.bak.$(date +%Y%m%d-%H%M%S)"

echo "==> 1. Vérif container injaz_web actif"
if ! docker ps --format '{{.Names}}' | grep -q '^injaz_web$'; then
  echo "ERREUR : container injaz_web n'est pas démarré. Lance d'abord :"
  echo "  cd /home/adil/injaz && docker compose up -d"
  exit 1
fi
curl -sS -o /dev/null -w "  HTTP local 127.0.0.1:8090 = %{http_code}\n" http://127.0.0.1:8090/

echo ""
echo "==> 2. Sauvegarde du config.yml actuel"
sudo cp "$CONFIG" "$BACKUP"
echo "  Backup : $BACKUP"

echo ""
echo "==> 3. Vérification : hostname déjà présent ?"
if sudo grep -q "$HOSTNAME" "$CONFIG"; then
  echo "  Hostname déjà présent, je remplace l'entrée existante"
  sudo python3 -c "
import re
p = '$CONFIG'
with open(p) as f: c = f.read()
# Supprime l'ancien bloc (hostname + 2 lignes suivantes)
c = re.sub(r'^  - hostname: $HOSTNAME\n    service: [^\n]+\n\n?', '', c, flags=re.MULTILINE)
with open(p, 'w') as f: f.write(c)
"
fi

echo ""
echo "==> 4. Injection du nouveau routage avant le fallback 404"
sudo python3 -c "
p = '$CONFIG'
with open(p) as f: c = f.read()
block = '  - hostname: $HOSTNAME\n    service: $ORIGIN\n\n'
# Insère juste avant le bloc fallback (- service: http_status:404)
if '  - service: http_status:404' in c:
    c = c.replace('  - service: http_status:404', block + '  - service: http_status:404')
else:
    c += '\n' + block
with open(p, 'w') as f: f.write(c)
print('  Inséré')
"

echo ""
echo "==> 5. Validation syntaxe du config.yml"
cloudflared tunnel ingress validate --config "$CONFIG" || { echo "ERREUR config invalide, restore backup"; sudo cp "$BACKUP" "$CONFIG"; exit 1; }

echo ""
echo "==> 6. Création de la route DNS sur Cloudflare (CNAME auto)"
cloudflared tunnel route dns "$TUNNEL_ID" "$HOSTNAME" || echo "  (peut échouer si DNS existe déjà - non bloquant)"

echo ""
echo "==> 7. Restart cloudflared"
sudo systemctl restart cloudflared
sleep 2
systemctl is-active cloudflared && echo "  cloudflared actif"

echo ""
echo "==> 8. Test final (peut prendre 30s pour propagation DNS)"
echo "  Tentative dans 5s..."
sleep 5
HTTP=$(curl -sS -o /dev/null -w "%{http_code}" "https://$HOSTNAME/" || echo "fail")
echo "  https://$HOSTNAME/ -> HTTP $HTTP"

echo ""
echo "============================================================"
echo "DEPLOIEMENT TERMINE"
echo "Site accessible sur : https://$HOSTNAME/"
echo "Backup config : $BACKUP"
echo "============================================================"
echo ""
echo "NOTES Cloudflare dashboard (à vérifier manuellement) :"
echo "  - SSL/TLS mode : Full (Strict) recommandé"
echo "  - Always Use HTTPS : ON"
echo "  - Auto Minify CSS/JS/HTML : ON"
echo "  - Brotli compression : ON"
echo "  - Cache level : Standard"
echo "  - Browser cache TTL : 4 hours"
