<?php
/**
 * Archive template : injaz_news (URL /news/)
 * Layout masonry 3 colonnes, cards image-on-top + tag/date + titre bold.
 */
if ( ! defined( 'ABSPATH' ) ) exit;

get_header(); ?>

<section class="news-listing">
  <div class="container">

    <?php if ( have_posts() ) : ?>
      <div class="news-masonry">
        <?php while ( have_posts() ) : the_post(); ?>
          <article class="news-card-v2">
            <a href="<?php the_permalink(); ?>" aria-label="<?php the_title_attribute(); ?>">
              <?php if ( has_post_thumbnail() ) {
                  the_post_thumbnail( 'large', [ 'loading' => 'lazy' ] );
              } else {
                  echo '<div style="aspect-ratio:16/10;background:#E5E7EB;border-radius:4px;"></div>';
              } ?>
            </a>
            <div class="meta-line">
              <span class="bar" aria-hidden="true"></span>
              <span class="cat">COMMUNIQUÉS DE PRESSE</span>
              <span class="sep" aria-hidden="true">•</span>
              <span class="date"><?php echo esc_html( get_the_date( 'd/m/Y' ) ); ?></span>
            </div>
            <h3>
              <a href="<?php the_permalink(); ?>"><?php the_title(); ?></a>
            </h3>
          </article>
        <?php endwhile; ?>
      </div>

      <?php
      // Pagination
      the_posts_pagination( [
          'mid_size'  => 2,
          'prev_text' => '← Précédent',
          'next_text' => 'Suivant →',
      ] );
      ?>

    <?php else : ?>
      <p style="text-align:center;padding:80px 0;">Aucune actualité pour le moment.</p>
    <?php endif; ?>

  </div>
</section>

<?php get_footer(); ?>
