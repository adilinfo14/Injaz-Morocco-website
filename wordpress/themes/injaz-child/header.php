<?php
/**
 * INJAZ Child — Header
 */
if ( ! defined( 'ABSPATH' ) ) exit;
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="profile" href="https://gmpg.org/xfn/11">
<link rel="icon" type="image/svg+xml" href="<?php echo esc_url( get_stylesheet_directory_uri() . '/img/favicon.svg' ); ?>">
<link rel="apple-touch-icon" href="<?php echo esc_url( get_stylesheet_directory_uri() . '/img/favicon.svg' ); ?>">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>

<div class="color-bar" aria-hidden="true"></div>
<header class="site-header">
  <div class="container-wide header-inner">
    <a href="<?php echo esc_url( home_url( '/' ) ); ?>" class="brand" aria-label="<?php bloginfo( 'name' ); ?>">
      <img src="<?php echo esc_url( get_stylesheet_directory_uri() . '/img/injaz-logo-2024.svg' ); ?>" alt="<?php bloginfo( 'name' ); ?> — Membre de JA Worldwide" class="brand-logo">
    </a>

    <nav class="nav-main" aria-label="Navigation principale">
      <?php
      wp_nav_menu( [
          'theme_location' => 'primary',
          'container'      => false,
          'menu_class'     => '',
          'fallback_cb'    => function () {
              echo '<ul>';
              echo '<li><a href="' . esc_url( home_url( '/' ) ) . '">Accueil</a></li>';
              echo '<li><a href="' . esc_url( home_url( '/injaz-morocco/' ) ) . '">L\'asso</a></li>';
              echo '<li><a href="' . esc_url( home_url( '/nos-programmes/' ) ) . '">Programmes</a></li>';
              echo '<li><a href="' . esc_url( home_url( '/sengager/' ) ) . '">S\'engager</a></li>';
              echo '<li><a href="' . esc_url( home_url( '/bibliotheque/' ) ) . '">Bibliothèque</a></li>';
              echo '<li><a href="' . esc_url( home_url( '/news/' ) ) . '">News</a></li>';
              echo '<li><a href="' . esc_url( home_url( '/contacts/' ) ) . '">Contact</a></li>';
              echo '</ul>';
          },
      ] );
      ?>
    </nav>

    <div class="header-actions">
      <button class="search-icon" aria-label="Rechercher" onclick="document.querySelector('.search-overlay')?.classList.toggle('open')">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"></circle><path d="m21 21-4.3-4.3"></path></svg>
      </button>
      <div class="lang-switch" role="group" aria-label="Langue">
        <a href="#" data-gt-lang="fr" class="active">FR</a>
        <a href="#" data-gt-lang="en">EN</a>
        <a href="#" data-gt-lang="ar">AR</a>
      </div>
      <!-- Google Translate Element (caché, déclenché par les boutons FR/EN/AR ci-dessus) -->
      <div id="google_translate_element" style="position:absolute;left:-9999px;top:-9999px;visibility:hidden;" aria-hidden="true"></div>
      <button class="nav-toggle" aria-label="Menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<main id="content">
