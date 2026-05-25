#!/usr/bin/env sh
# Script lancé DANS le container wpcli pour créer pages + news + programmes
set -e
cd /var/www/html

echo "===== 1. PAGES PRINCIPALES ====="

create_page() {
    SLUG=$1
    TITLE=$2
    CONTENT=$3
    EXISTING=$(wp post list --post_type=page --name="$SLUG" --field=ID 2>/dev/null || true)
    if [ -n "$EXISTING" ]; then
        echo "  SKIP    $SLUG (existe deja, ID $EXISTING)"
    else
        ID=$(wp post create --post_type=page --post_status=publish --post_name="$SLUG" --post_title="$TITLE" --post_content="$CONTENT" --porcelain 2>/dev/null)
        echo "  CREATE  $SLUG (ID $ID)"
    fi
}

create_page "accueil" "Accueil" "<!-- wp:paragraph --><p>Donner a chaque jeune les moyens d entreprendre sa propre reussite. Nous formons les eleves et etudiants marocains a l entrepreneuriat, a l employabilite et a la litteratie financiere.</p><!-- /wp:paragraph -->"

create_page "injaz-morocco" "INJAZ Morocco" "<!-- wp:paragraph --><p>INJAZ Al Maghrib est une association a but non lucratif qui prepare la jeunesse marocaine a reussir dans une economie mondiale. Affiliee au reseau international Junior Achievement Worldwide.</p><!-- /wp:paragraph -->"

create_page "nos-programmes" "Nos Programmes" "<!-- wp:paragraph --><p>Trois plateformes pensees comme un continuum, du premier contact avec l entrepreneuriat jusqu a la creation de sa premiere activite : INJAZ Academy, INJAZ Factory, Cellule ministerielle.</p><!-- /wp:paragraph -->"

create_page "sengager" "S'engager" "<!-- wp:paragraph --><p>Devenir benevole, partenaire ou donateur : toutes les manieres de soutenir INJAZ Al Maghrib et la jeunesse marocaine. Trois a cinq heures par mois suffisent pour faire la difference.</p><!-- /wp:paragraph -->"

create_page "bibliotheque" "Bibliotheque" "<!-- wp:paragraph --><p>Rapports annuels, appels d offres, supports pedagogiques, documents institutionnels en libre acces.</p><!-- /wp:paragraph -->"

create_page "contacts" "Contacts" "<!-- wp:paragraph --><p>Une question, une demande de partenariat, une candidature : choisissez le bon canal et nous reviendrons vers vous rapidement. Le siege national d INJAZ Al Maghrib se trouve a Casablanca.</p><!-- /wp:paragraph -->"

create_page "academy" "INJAZ Academy" "<!-- wp:paragraph --><p>Notre plateforme scolaire et universitaire : des programmes structures, animes en classe par des cadres benevoles, qui eveillent l esprit d initiative et preparent a la vie active.</p><!-- /wp:paragraph -->"

create_page "factory" "INJAZ Factory" "<!-- wp:paragraph --><p>Notre incubateur pour les 18-30 ans qui ont une idee et veulent la transformer en projet viable, en six mois d accompagnement intensif.</p><!-- /wp:paragraph -->"

create_page "ministere" "Cellule ministerielle" "<!-- wp:paragraph --><p>Une convention-cadre avec le Ministere de l Education Nationale pour demultiplier la culture entrepreneuriale dans l ecole publique.</p><!-- /wp:paragraph -->"

create_page "partenaires" "Partenaires" "<!-- wp:paragraph --><p>Plus de 120 entreprises, institutions et fondations s engagent a nos cotes pour demultiplier l impact sur le terrain.</p><!-- /wp:paragraph -->"

create_page "medias" "Medias" "<!-- wp:paragraph --><p>Photos, videos et reportages : la galerie medias d INJAZ Al Maghrib. Plongez dans l ambiance des competitions, ateliers et evenements a travers le Royaume.</p><!-- /wp:paragraph -->"

create_page "boutique" "Boutique solidaire" "<!-- wp:paragraph --><p>Chaque achat soutient une junior-entreprise INJAZ et finance l accompagnement de la prochaine generation.</p><!-- /wp:paragraph -->"

create_page "mentions-legales" "Mentions legales" "<!-- wp:paragraph --><p>Mentions legales et informations editoriales d INJAZ Al Maghrib.</p><!-- /wp:paragraph -->"

create_page "politique-confidentialite" "Politique de confidentialite" "<!-- wp:paragraph --><p>La presente politique de confidentialite decrit comment INJAZ Al Maghrib collecte, utilise et protege vos donnees personnelles, en conformite avec le RGPD et la loi 09-08 marocaine relative a la protection des donnees personnelles.</p><!-- /wp:paragraph -->"

echo ""
echo "===== 2. SET HOMEPAGE ====="
HOME_ID=$(wp post list --post_type=page --name=accueil --field=ID)
wp option update show_on_front 'page' --quiet
wp option update page_on_front "$HOME_ID" --quiet
echo "  Homepage = page accueil (ID $HOME_ID)"

echo ""
echo "===== 3. ACTUALITES (CPT injaz_news) ====="

create_news() {
    SLUG=$1
    TITLE=$2
    DATE=$3
    CONTENT=$4
    EXISTING=$(wp post list --post_type=injaz_news --name="$SLUG" --field=ID 2>/dev/null || true)
    if [ -z "$EXISTING" ]; then
        ID=$(wp post create --post_type=injaz_news --post_status=publish --post_name="$SLUG" --post_title="$TITLE" --post_date="$DATE" --post_content="$CONTENT" --porcelain 2>/dev/null)
        echo "  CREATE  news/$SLUG (ID $ID)"
    else
        echo "  SKIP    news/$SLUG"
    fi
}

create_news "company-program-finale-2025" "La finale nationale du Company Program revele 23 junior-entreprises" "2026-05-15 10:00:00" "<!-- wp:paragraph --><p>Le Company Program est notre programme phare en lycee : creer une veritable mini-entreprise sur une annee scolaire. La finale nationale 2025 a rassemble les meilleures equipes du Royaume.</p><!-- /wp:paragraph -->"

create_news "assemblee-generale-2026" "Assemblee generale ordinaire : feuille de route 2026-2028 adoptee" "2026-05-02 10:00:00" "<!-- wp:paragraph --><p>La gouvernance d INJAZ Al Maghrib a adopte a l unanimite la feuille de route triennale 2026-2028.</p><!-- /wp:paragraph -->"

create_news "yec-caire-2025" "Les juniors marocains a la Youth Entrepreneurship Celebration du Caire" "2026-04-18 10:00:00" "<!-- wp:paragraph --><p>L edition 2025 s est tenue au Caire et a rassemble des delegations de 15 pays. Deux equipes marocaines distinguees.</p><!-- /wp:paragraph -->"

create_news "factory-oujda-printemps" "Lancement d une nouvelle session d INJAZ Factory a Oujda" "2026-04-03 10:00:00" "<!-- wp:paragraph --><p>Notre incubateur INJAZ Factory s etend a l Oriental avec l ouverture officielle d un pole regional a Oujda.</p><!-- /wp:paragraph -->"

create_news "partenariat-secteur-agricole" "Signature d un protocole d accord avec un acteur majeur du secteur agricole" "2026-03-22 10:00:00" "<!-- wp:paragraph --><p>Un programme dedie aux jeunes ruraux verra le jour a la rentree 2026 dans trois regions pilotes.</p><!-- /wp:paragraph -->"

create_news "portraits-benevoles" "Portraits : trois benevoles racontent ce que leur a appris l animation en classe" "2026-03-14 10:00:00" "<!-- wp:paragraph --><p>Le benevolat est au coeur du modele INJAZ. Trois portraits pour comprendre ce qui pousse a s engager.</p><!-- /wp:paragraph -->"

create_news "innovation-camp-mobilite" "Innovation Camp universitaire : 24 heures pour repenser la mobilite urbaine" "2026-02-28 10:00:00" "<!-- wp:paragraph --><p>Cent etudiants, six equipes finalistes, un defi soumis par une grande entreprise du transport.</p><!-- /wp:paragraph -->"

create_news "rapport-impact-2025" "Rapport d impact 2025 : les chiffres et ce qu ils disent vraiment" "2026-02-10 10:00:00" "<!-- wp:paragraph --><p>Notre rapport d impact 2025 est en ligne. Analyse qualitative menee avec un cabinet d evaluation independant.</p><!-- /wp:paragraph -->"

create_news "reunion-alumni-2026" "Reunion annuelle des anciens : 400 alumni rassembles a Casablanca" "2026-01-20 10:00:00" "<!-- wp:paragraph --><p>Temoignages, panels et mise en reseau pour la communaute grandissante des anciens d INJAZ.</p><!-- /wp:paragraph -->"

echo ""
echo "===== 4. PROGRAMMES (CPT injaz_programme) ====="

create_prog() {
    SLUG=$1
    TITLE=$2
    CONTENT=$3
    EXISTING=$(wp post list --post_type=injaz_programme --name="$SLUG" --field=ID 2>/dev/null || true)
    if [ -z "$EXISTING" ]; then
        ID=$(wp post create --post_type=injaz_programme --post_status=publish --post_name="$SLUG" --post_title="$TITLE" --post_content="$CONTENT" --porcelain 2>/dev/null)
        echo "  CREATE  programmes/$SLUG (ID $ID)"
    else
        echo "  SKIP    programmes/$SLUG"
    fi
}

create_prog "company-program" "Company Program" "<!-- wp:paragraph --><p>Le programme emblematique d INJAZ : creer une mini-entreprise sur une annee scolaire. Lycee, 16-18 ans.</p><!-- /wp:paragraph -->"

create_prog "its-my-business" "It's My Business" "<!-- wp:paragraph --><p>Premier contact des collegiens avec l idee d entreprise. College, 13-15 ans, 6-8 seances.</p><!-- /wp:paragraph -->"

create_prog "job-shadow-day" "Job Shadow Day" "<!-- wp:paragraph --><p>Une journee immersive en entreprise pour decouvrir un metier reel. Lycee et universite, 1 journee.</p><!-- /wp:paragraph -->"

create_prog "be-a-banker" "Be a Banker" "<!-- wp:paragraph --><p>Module de litteratie financiere : epargne, credit, budget personnel. Universite, 18+.</p><!-- /wp:paragraph -->"

create_prog "innovation-camp" "Innovation Camp" "<!-- wp:paragraph --><p>Hackathon de 24h sur un defi soumis par une entreprise partenaire. Universite, 18+.</p><!-- /wp:paragraph -->"

create_prog "career-success" "Career Success" "<!-- wp:paragraph --><p>Preparation a la recherche d emploi : CV, entretien, posture, simulation de recrutement.</p><!-- /wp:paragraph -->"

echo ""
echo "===== 5. MENU DE NAVIGATION ====="
MENU_ID=$(wp menu list --fields=term_id,name --format=csv 2>/dev/null | grep "Menu principal" | head -1 | cut -d, -f1)
if [ -z "$MENU_ID" ]; then
    MENU_ID=$(wp menu create "Menu principal" --porcelain)
    echo "  Menu cree : ID $MENU_ID"
fi

for slug in injaz-morocco nos-programmes sengager bibliotheque contacts; do
    PAGE_ID=$(wp post list --post_type=page --name="$slug" --field=ID)
    if [ -n "$PAGE_ID" ]; then
        wp menu item add-post "$MENU_ID" "$PAGE_ID" 2>/dev/null || true
    fi
done

wp menu location assign "$MENU_ID" primary 2>/dev/null || true
echo "  Menu attache au location primary"

echo ""
echo "===== STATS FINALES ====="
echo "Pages          : $(wp post list --post_type=page --format=count)"
echo "Actualites     : $(wp post list --post_type=injaz_news --format=count)"
echo "Programmes     : $(wp post list --post_type=injaz_programme --format=count)"
echo "Medias         : $(wp post list --post_type=attachment --format=count)"
echo "Active plugins : $(wp plugin list --status=active --format=count)"
echo "DONE"
