<?php
/**
 * INJAZ Child — Footer
 */
if ( ! defined( 'ABSPATH' ) ) exit;
?>
</main><!-- #content -->

<footer class="site-footer">
  <div class="container-full">
    <div class="footer-grid">

      <div class="footer-brand">
        <a href="<?php echo esc_url( home_url( '/' ) ); ?>" class="brand" aria-label="Accueil">
          <img src="<?php echo esc_url( get_stylesheet_directory_uri() . '/img/injaz-logo-2024-white.svg' ); ?>" alt="<?php bloginfo( 'name' ); ?>" class="brand-logo">
        </a>
        <p>Préparer la jeunesse marocaine à entreprendre. Membre du réseau Junior Achievement Worldwide depuis plus de 20 ans.</p>
        <div class="socials">
          <a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M22 12c0-5.523-4.477-10-10-10S2 6.477 2 12c0 4.991 3.657 9.128 8.438 9.878v-6.987h-2.54V12h2.54V9.797c0-2.506 1.492-3.89 3.777-3.89 1.094 0 2.238.195 2.238.195v2.46h-1.26c-1.243 0-1.63.771-1.63 1.562V12h2.773l-.443 2.89h-2.33v6.988C18.343 21.128 22 16.991 22 12z"/></svg></a>
          <a href="#" aria-label="X / Twitter"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg></a>
          <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2c2.717 0 3.056.01 4.122.06 1.065.05 1.79.217 2.428.465.66.254 1.216.598 1.772 1.153a4.908 4.908 0 0 1 1.153 1.772c.247.637.415 1.363.465 2.428.047 1.066.06 1.405.06 4.122 0 2.717-.01 3.056-.06 4.122-.05 1.065-.218 1.79-.465 2.428a4.883 4.883 0 0 1-1.153 1.772 4.915 4.915 0 0 1-1.772 1.153c-.637.247-1.363.415-2.428.465-1.066.047-1.405.06-4.122.06-2.717 0-3.056-.01-4.122-.06-1.065-.05-1.79-.218-2.428-.465a4.89 4.89 0 0 1-1.772-1.153 4.904 4.904 0 0 1-1.153-1.772c-.248-.637-.415-1.363-.465-2.428C2.013 15.056 2 14.717 2 12c0-2.717.01-3.056.06-4.122.05-1.066.217-1.79.465-2.428a4.88 4.88 0 0 1 1.153-1.772A4.897 4.897 0 0 1 5.45 2.525c.638-.248 1.362-.415 2.428-.465C8.944 2.013 9.283 2 12 2zm0 5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm6.5-.25a1.25 1.25 0 0 0-2.5 0 1.25 1.25 0 0 0 2.5 0zM12 9a3 3 0 1 1 0 6 3 3 0 0 1 0-6z"/></svg></a>
          <a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14M18.5 18.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.32 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.79M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg></a>
          <a href="#" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.582 7.184c-.231-.876-.913-1.566-1.78-1.802C18.246 5 12 5 12 5s-6.246 0-7.802.382c-.867.236-1.549.926-1.78 1.802C2 8.75 2 12 2 12s0 3.25.418 4.816c.231.876.913 1.566 1.78 1.802C5.754 19 12 19 12 19s6.246 0 7.802-.382c.867-.236 1.549-.926 1.78-1.802C22 15.25 22 12 22 12s0-3.25-.418-4.816zM10 15V9l5.196 3L10 15z"/></svg></a>
        </div>
      </div>

      <div class="footer-col">
        <h4>L'association</h4>
        <ul>
          <li><a href="<?php echo esc_url( home_url( '/injaz-morocco/' ) ); ?>">INJAZ Morocco</a></li>
          <li><a href="<?php echo esc_url( home_url( '/nos-programmes/' ) ); ?>">Nos programmes</a></li>
          <li><a href="<?php echo esc_url( home_url( '/academy/' ) ); ?>">INJAZ Academy</a></li>
          <li><a href="<?php echo esc_url( home_url( '/factory/' ) ); ?>">INJAZ Factory</a></li>
          <li><a href="<?php echo esc_url( home_url( '/ministere/' ) ); ?>">Cellule ministérielle</a></li>
          <li><a href="<?php echo esc_url( home_url( '/partenaires/' ) ); ?>">Partenaires</a></li>
        </ul>
      </div>

      <div class="footer-col">
        <h4>S'impliquer</h4>
        <ul>
          <li><a href="<?php echo esc_url( home_url( '/sengager/' ) ); ?>">Bénévolat</a></li>
          <li><a href="<?php echo esc_url( home_url( '/sengager/' ) ); ?>">Partenariat</a></li>
          <li><a href="<?php echo esc_url( home_url( '/news/' ) ); ?>">Actualités</a></li>
          <li><a href="<?php echo esc_url( home_url( '/bibliotheque/' ) ); ?>">Bibliothèque</a></li>
          <li><a href="<?php echo esc_url( home_url( '/contacts/' ) ); ?>">Nous contacter</a></li>
        </ul>
      </div>

      <div class="footer-col newsletter">
        <h4>Newsletter</h4>
        <p>Recevez nos actualités, événements et appels à candidature.</p>
        <form data-demo>
          <input type="email" placeholder="votre@email.com" required>
          <button type="submit">S'abonner</button>
        </form>
      </div>

    </div>

    <div class="footer-bottom">
      <div>© <?php echo date( 'Y' ); ?> INJAZ Al Maghrib · Tous droits réservés</div>
      <div class="footer-legal-links">
        <a href="<?php echo esc_url( home_url( '/mentions-legales/' ) ); ?>">Mentions légales</a>
        <a href="<?php echo esc_url( home_url( '/politique-confidentialite/' ) ); ?>">Confidentialité</a>
        <a href="<?php echo esc_url( home_url( '/contacts/' ) ); ?>">Contact</a>
      </div>
    </div>

  </div>
</footer>

<?php wp_footer(); ?>
</body>
</html>
