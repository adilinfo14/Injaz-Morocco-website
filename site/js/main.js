// INJAZ — interactions de base
(function () {
  // Header transparent → solide au scroll (homepage + pages avec bannière)
  {
    const header = document.querySelector(".site-header");
    const banner = document.querySelector(".hero-immersive, .page-banner");
    if (header && banner) {
      const update = () => {
        const trigger = banner.offsetHeight - 80;
        header.classList.toggle("is-scrolled", window.scrollY > trigger);
      };
      window.addEventListener("scroll", update, { passive: true });
      update();
    }
  }

  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".nav-main");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      nav.classList.toggle("open");
      const expanded = nav.classList.contains("open");
      toggle.setAttribute("aria-expanded", expanded);
    });
  }

  // Animation des compteurs
  const counters = document.querySelectorAll("[data-count]");
  if (counters.length && "IntersectionObserver" in window) {
    const animate = (el) => {
      const target = parseInt(el.dataset.count, 10);
      const suffix = el.dataset.suffix || "";
      const duration = 1400;
      const start = performance.now();
      const tick = (now) => {
        const p = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * eased).toLocaleString("fr-FR") + suffix;
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    };
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          animate(e.target);
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.3 });
    counters.forEach((c) => io.observe(c));
  }

  // Newsletter et formulaires : juste un message
  document.querySelectorAll("form[data-demo]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const msg = form.querySelector(".form-feedback");
      if (msg) {
        msg.textContent = "Merci, votre message a bien été enregistré (démo).";
        msg.style.display = "block";
      }
      form.reset();
    });
  });

  // Sélecteur de langue : cookie googtrans + reload (méthode native Google Translate Element)
  // Au chargement, marque le bouton actif selon la langue courante
  const currentLang = (document.cookie.match(/googtrans=\/[a-z]+\/([a-z-]+)/) || [, "fr"])[1];
  document.querySelectorAll(".lang-switch [data-gt-lang]").forEach((b) => {
    b.classList.toggle("active", b.dataset.gtLang === currentLang);
  });

  document.querySelectorAll(".lang-switch a[data-gt-lang], .lang-switch button[data-gt-lang]").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      const lang = btn.dataset.gtLang;
      const host = window.location.hostname;

      // Efface cookies googtrans existants (toutes variantes de domaine + root)
      const rootDomain = host.split(".").slice(-2).join(".");
      ["", "; domain=" + host, "; domain=." + host, "; domain=." + rootDomain].forEach((d) => {
        document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/" + d;
      });

      // Pose le nouveau cookie si pas la langue par défaut
      if (lang !== "fr") {
        const val = "/fr/" + lang;
        const opts = "; path=/; samesite=lax";
        document.cookie = "googtrans=" + val + opts;
        document.cookie = "googtrans=" + val + opts + "; domain=" + host;
        document.cookie = "googtrans=" + val + opts + "; domain=." + host;
        document.cookie = "googtrans=" + val + opts + "; domain=." + rootDomain;
      }

      // Petit délai pour que le cookie soit bien commit avant le reload (utile pour AR)
      setTimeout(() => window.location.reload(), 50);
    });
  });

  // Menu mobile : hamburger toggle
  const navToggle = document.querySelector(".nav-toggle");
  const navMain = document.querySelector(".nav-main");
  if (navToggle && navMain) {
    navToggle.addEventListener("click", () => {
      const isOpen = navMain.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", String(isOpen));
      navToggle.classList.toggle("open", isOpen);
      document.body.classList.toggle("nav-open", isOpen);
    });
    // Ferme au clic sur un lien
    navMain.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => {
        navMain.classList.remove("open");
        navToggle.classList.remove("open");
        document.body.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
      })
    );
  }

  // Video modal : ouvre une vidéo YouTube en lightbox
  const modal = document.querySelector(".video-modal");
  const modalIframe = modal && modal.querySelector("iframe");
  const closeModal = () => {
    if (!modal) return;
    modal.classList.remove("open");
    document.body.classList.remove("no-scroll");
    if (modalIframe) modalIframe.src = "";  // stop la vidéo
  };
  document.querySelectorAll("[data-video-id]").forEach((trigger) => {
    trigger.addEventListener("click", (e) => {
      e.preventDefault();
      const id = trigger.dataset.videoId;
      if (!modal || !modalIframe || !id) return;
      modalIframe.src = `https://www.youtube.com/embed/${id}?autoplay=1&rel=0`;
      modal.classList.add("open");
      document.body.classList.add("no-scroll");
    });
  });
  if (modal) {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeModal();
    });
    const closeBtn = modal.querySelector(".video-modal-close");
    if (closeBtn) closeBtn.addEventListener("click", closeModal);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && modal.classList.contains("open")) closeModal();
    });
  }
})();
