<?php
/**
 * Plugin Name: INJAZ Custom Post Types
 * Description: Custom Post Types : Actualités (injaz_news) et Programmes (injaz_programme).
 * Version: 1.0.0
 * Author: Refonte INJAZ
 * Text Domain: injaz-cpt
 */

if ( ! defined( 'ABSPATH' ) ) exit;

add_action( 'init', function () {

    // CPT : Actualités
    register_post_type( 'injaz_news', [
        'label' => 'Actualités',
        'labels' => [
            'name'               => 'Actualités',
            'singular_name'      => 'Actualité',
            'add_new'            => 'Ajouter',
            'add_new_item'       => 'Ajouter une actualité',
            'edit_item'          => 'Modifier l\'actualité',
            'new_item'           => 'Nouvelle actualité',
            'view_item'          => 'Voir l\'actualité',
            'search_items'       => 'Rechercher',
            'menu_name'          => 'Actualités',
        ],
        'public'             => true,
        'has_archive'        => 'news',
        'rewrite'            => [ 'slug' => 'news', 'with_front' => false ],
        'menu_position'      => 5,
        'menu_icon'          => 'dashicons-megaphone',
        'supports'           => [ 'title', 'editor', 'thumbnail', 'excerpt', 'author', 'revisions' ],
        'show_in_rest'       => true,
        'taxonomies'         => [ 'injaz_news_category' ],
    ] );

    // Taxonomie : catégorie d'actualité (compétition, communiqué, événement, etc.)
    register_taxonomy( 'injaz_news_category', 'injaz_news', [
        'label'             => 'Catégories actualités',
        'public'            => true,
        'hierarchical'      => true,
        'show_in_rest'      => true,
        'rewrite'           => [ 'slug' => 'news/categorie' ],
    ] );

    // CPT : Programmes
    register_post_type( 'injaz_programme', [
        'label' => 'Programmes',
        'labels' => [
            'name'               => 'Programmes',
            'singular_name'      => 'Programme',
            'add_new'            => 'Ajouter',
            'add_new_item'       => 'Ajouter un programme',
            'edit_item'          => 'Modifier le programme',
            'menu_name'          => 'Programmes',
        ],
        'public'             => true,
        'has_archive'        => 'programmes',
        'rewrite'            => [ 'slug' => 'programmes', 'with_front' => false ],
        'menu_position'      => 6,
        'menu_icon'          => 'dashicons-welcome-learn-more',
        'supports'           => [ 'title', 'editor', 'thumbnail', 'excerpt', 'revisions' ],
        'show_in_rest'       => true,
        'taxonomies'         => [ 'injaz_programme_niveau' ],
    ] );

    // Taxonomie : niveau (collège, lycée, université, jeune diplômé)
    register_taxonomy( 'injaz_programme_niveau', 'injaz_programme', [
        'label'             => 'Niveau ciblé',
        'public'            => true,
        'hierarchical'      => true,
        'show_in_rest'      => true,
    ] );

});

// Flush rewrite rules à l'activation
register_activation_hook( __FILE__, function () {
    flush_rewrite_rules();
});
register_deactivation_hook( __FILE__, function () {
    flush_rewrite_rules();
});
