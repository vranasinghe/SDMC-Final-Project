/*!
 * SDMC site script — replaces the template's theme.js and inline scripts.
 * Plain JavaScript, no jQuery dependency. Every feature is optional: if this
 * file fails to load, all content stays visible and links still work.
 */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------------------------------------------------- sticky header
     Same behaviour as the template (adds .sticky after 100px of scroll). */
  function stickyHeader() {
    var header = document.getElementById('sticky-header');
    if (!header) return;
    var ticking = false;
    function update() {
      header.classList.toggle('sticky', window.scrollY >= 100);
      ticking = false;
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { window.requestAnimationFrame(update); ticking = true; }
    }, { passive: true });
    update();
  }

  /* ---------------------------------------------------------- mobile navigation
     Disclosure pattern: button[aria-expanded] controls the panel; Escape closes
     and returns focus to the toggle; submenus are nested disclosures. */
  function mobileNav() {
    var toggle = document.querySelector('.sdmc-menu-toggle');
    var panel = toggle && document.getElementById(toggle.getAttribute('aria-controls'));
    if (!toggle || !panel) return;

    function setOpen(open) {
      toggle.setAttribute('aria-expanded', String(open));
      panel.hidden = !open;
      document.body.classList.toggle('sdmc-menu-open', open);
    }
    toggle.addEventListener('click', function () {
      setOpen(toggle.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        toggle.focus();
      }
    });
    // Close when the viewport grows to desktop so the panel never lingers hidden-open.
    var mq = window.matchMedia('(min-width: 992px)');
    var onChange = function (ev) { if (ev.matches) setOpen(false); };
    if (mq.addEventListener) mq.addEventListener('change', onChange); else if (mq.addListener) mq.addListener(onChange);

    panel.querySelectorAll('.sdmc-subnav-toggle').forEach(function (btn) {
      var sub = document.getElementById(btn.getAttribute('aria-controls'));
      if (!sub) return;
      btn.addEventListener('click', function () {
        var open = btn.getAttribute('aria-expanded') !== 'true';
        btn.setAttribute('aria-expanded', String(open));
        sub.hidden = !open;
      });
    });
  }

  /* ---------------------------------------------------------- desktop dropdown: Escape closes */
  function desktopDropdowns() {
    document.querySelectorAll('.consen_menu .nav_scroll > li').forEach(function (li) {
      var sub = li.querySelector('.sub-menu');
      if (!sub) return;
      li.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
          var link = li.querySelector('a');
          if (link) link.focus();
          sub.style.visibility = 'hidden';
          sub.style.opacity = '0';
          li.addEventListener('focusout', function reset() {
            if (!li.contains(document.activeElement)) { sub.style.visibility = ''; sub.style.opacity = ''; li.removeEventListener('focusout', reset); }
          });
          li.addEventListener('mouseleave', function resetHover() { sub.style.visibility = ''; sub.style.opacity = ''; li.removeEventListener('mouseleave', resetHover); });
        }
      });
    });
  }

  /* ---------------------------------------------------------- back to top (single implementation) */
  function backToTop() {
    var btn = document.querySelector('.sdmc-back-to-top');
    if (!btn) return;
    window.addEventListener('scroll', function () {
      btn.classList.toggle('is-visible', window.scrollY > 300);
    }, { passive: true });
    btn.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
      var main = document.getElementById('main');
      if (main) main.focus({ preventScroll: true });
    });
  }

  /* ---------------------------------------------------------- scroll reveal (WOW.js)
     Only when the user has not asked for reduced motion. */
  function reveal() {
    if (reduceMotion || typeof window.WOW !== 'function') return;
    try { new window.WOW({ mobile: false, live: false }).init(); } catch (e) { /* content stays visible */ }
  }

  function init() {
    stickyHeader();
    mobileNav();
    desktopDropdowns();
    backToTop();
    reveal();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
