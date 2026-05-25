<?php
/**
 * INJAZ Child theme — bootstrap
 */

if ( ! defined( 'ABSPATH' ) ) exit;

// Enqueue parent + child styles + JS
add_action( 'wp_enqueue_scripts', function () {
    wp_enqueue_style( 'hello-elementor', get_template_directory_uri() . '/style.css' );

    // Static styles complet (palette + composants + responsive — repris du site statique)
    if ( file_exists( get_stylesheet_directory() . '/static-styles.css' ) ) {
        wp_enqueue_style( 'injaz-static', get_stylesheet_directory_uri() . '/static-styles.css', [ 'hello-elementor' ], filemtime( get_stylesheet_directory() . '/static-styles.css' ) );
    }

    // Child overrides
    wp_enqueue_style( 'injaz-child', get_stylesheet_directory_uri() . '/style.css', [ 'injaz-static' ], filemtime( get_stylesheet_directory() . '/style.css' ) );

    // JS du site statique (compteurs, video modal, lang switcher)
    if ( file_exists( get_stylesheet_directory() . '/main.js' ) ) {
        wp_enqueue_script( 'injaz-main', get_stylesheet_directory_uri() . '/main.js', [], filemtime( get_stylesheet_directory() . '/main.js' ), true );
    }

    // Google Fonts
    wp_enqueue_style( 'injaz-fonts', 'https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Roboto:wght@400;500;700&family=Dancing+Script:wght@600;700&family=Noto+Kufi+Arabic:wght@400;500;700&display=swap', [], null );
});

// Theme supports
add_action( 'after_setup_theme', function () {
    add_theme_support( 'title-tag' );
    add_theme_support( 'post-thumbnails' );
    add_theme_support( 'html5', [ 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script' ] );
    add_theme_support( 'responsive-embeds' );
    add_theme_support( 'editor-styles' );

    // Menu locations
    register_nav_menus( [
        'primary' => 'Menu principal',
        'footer'  => 'Menu pied de page',
    ] );
});

// Skip-link a11y
add_action( 'wp_body_open', function () {
    echo '<a class="skip-link screen-reader-text" href="#content">Aller au contenu principal</a>';
});

// Body class : ajoute page-home sur la home, page-{slug} + has-banner sur les autres
add_filter( 'body_class', function ( $classes ) {
    if ( is_front_page() || is_home() ) {
        $classes[] = 'page-home';
    } elseif ( is_singular() ) {
        $post = get_post();
        if ( $post ) {
            $classes[] = 'page-' . $post->post_name;
        }
        // Toutes les pages singulières ont une bannière → menu transparent
        $classes[] = 'has-banner';
    } elseif ( is_archive() || is_post_type_archive() ) {
        $classes[] = 'has-banner';
    }
    return $classes;
});

// Security headers
add_action( 'send_headers', function () {
    if ( ! is_admin() ) {
        header( 'X-Content-Type-Options: nosniff' );
        header( 'X-Frame-Options: SAMEORIGIN' );
        header( 'Referrer-Policy: strict-origin-when-cross-origin' );
        header( 'Permissions-Policy: geolocation=(), microphone=(), camera=()' );
    }
});

// Désactive XML-RPC (sécurité)
add_filter( 'xmlrpc_enabled', '__return_false' );

if ( ! defined( 'DISALLOW_FILE_EDIT' ) ) define( 'DISALLOW_FILE_EDIT', true );

remove_action( 'wp_head', 'wp_generator' );
add_filter( 'the_generator', '__return_empty_string' );

// Désactive le site_icon par défaut de WP (la "W") — on utilise notre favicon SVG via header.php
add_filter( 'site_icon_meta_tags', '__return_empty_array' );
remove_action( 'wp_head', 'wp_site_icon' );

// Google Translate Element — chargé dans le footer pour traduction à la volée
add_action( 'wp_footer', function () { ?>
    <script>
    function googleTranslateElementInit() {
        new google.translate.TranslateElement({
            pageLanguage: 'fr',
            includedLanguages: 'fr,en,ar',
            layout: google.translate.TranslateElement.InlineLayout.SIMPLE,
            autoDisplay: false,
        }, 'google_translate_element');
    }
    </script>
    <script src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit" defer></script>
    <!-- Masque la bandeau "Translate" et le tooltip Google qui s'ajoute en haut -->
    <style>
    .goog-te-banner-frame.skiptranslate, .goog-tooltip, #goog-gt-tt { display: none !important; }
    body { top: 0 !important; }
    .skiptranslate iframe { visibility: hidden !important; }
    </style>
    <?php
});

add_filter( 'wp_max_upload_size', fn() => 50 * MB_IN_BYTES );

// Permet à Elementor de gérer toute la page (canvas template par défaut pour pages Elementor)
add_filter( 'theme_page_templates', function ( $templates ) {
    return $templates;
});
