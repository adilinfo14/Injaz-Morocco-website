<?php
/**
 * Template : page WP standard, full-width, sans titre auto.
 * Le contenu (Elementor HTML widget) gère son propre titre et layout.
 */
if ( ! defined( 'ABSPATH' ) ) exit;

get_header();
?>

<?php
while ( have_posts() ) :
    the_post();
    the_content();
endwhile;
?>

<?php get_footer(); ?>
