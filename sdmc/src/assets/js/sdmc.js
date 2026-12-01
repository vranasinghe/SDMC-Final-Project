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
    // If keyboard focus leaves the mobile header (e.g. Tab past the last link), close the menu so
    // focus never lands on page content hidden behind the open panel (WCAG 2.4.11).
    var header = toggle.closest('.sdmc-mobile-header');
    if (header) {
      header.addEventListener('focusout', function (e) {
        if (toggle.getAttribute('aria-expanded') === 'true' && e.relatedTarget && !header.contains(e.relatedTarget)) setOpen(false);
      });
    }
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

  /* ---------------------------------------------------------- scroll reveal (replaces WOW.js)
     WOW.js hid every `.wow` block with visibility:hidden until scrolled into view, which made
     links inside those blocks unfocusable and removed them from the accessibility tree
     (WCAG 2.1.1). This version:
       * only defers blocks that start BELOW the fold (nothing visible on load is hidden);
       * hides them with opacity only, so they stay focusable and readable by screen readers;
       * reveals a block instantly when keyboard focus enters it;
       * does nothing at all under prefers-reduced-motion or without IntersectionObserver.
     Effects (fadeInUp, …) come from animate-subset.css via the `.animated` class. */
  function reveal() {
    var blocks = Array.prototype.slice.call(document.querySelectorAll('.wow'));
    if (!blocks.length || reduceMotion || !('IntersectionObserver' in window)) return;
    var vh = window.innerHeight || document.documentElement.clientHeight;
    function show(el, animate) {
      if (!el.classList.contains('sdmc-reveal-pending')) return;
      el.classList.remove('sdmc-reveal-pending');
      if (animate) {
        var delay = el.getAttribute('data-wow-delay');
        if (delay) el.style.animationDelay = delay;
        el.classList.add('animated');
      }
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { show(en.target, true); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    blocks.forEach(function (el) {
      if (el.getBoundingClientRect().top < vh) return;   // already on screen: leave untouched
      el.classList.add('sdmc-reveal-pending');
      io.observe(el);
    });
    document.addEventListener('focusin', function (e) {
      var pending = e.target.closest && e.target.closest('.sdmc-reveal-pending');
      if (pending) { show(pending, false); io.unobserve(pending); }
    });
  }

  /* ---------------------------------------------------------- FAQ accordion
     Server-rendered with every answer visible (works without JS). Here we
     collapse all but the first and keep one panel open at a time, like the template. */
  function accordions() {
    document.querySelectorAll('[data-sdmc-accordion]').forEach(function (list) {
      var buttons = Array.prototype.slice.call(list.querySelectorAll('.sdmc-acc-btn'));
      function set(btn, open) {
        var panel = document.getElementById(btn.getAttribute('aria-controls'));
        btn.setAttribute('aria-expanded', String(open));
        if (panel) panel.hidden = !open;
      }
      buttons.forEach(function (btn) {
        set(btn, btn.getAttribute('aria-expanded') === 'true');
        btn.addEventListener('click', function () {
          var open = btn.getAttribute('aria-expanded') !== 'true';
          buttons.forEach(function (b) { if (b !== btn) set(b, false); });
          set(btn, open);
        });
      });
    });
  }

  /* ---------------------------------------------------------- consultation form
     Frontend-only phase: validates input and NEVER transmits data while the
     form has no approved endpoint (data-endpoint=""). Nothing is stored.
     Future contract: POST {endpoint} JSON → 202 { reference } | 400 { errors }. */
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var PHONE_RE = /^\+?[0-9 ()-]{9,20}$/;

  function consultationForms() {
    document.querySelectorAll('form[data-sdmc-form]').forEach(function (form) {
      var submit = form.querySelector('[data-sdmc-submit]');
      var summary = form.querySelector('.sdmc-form__summary');
      var status = form.querySelector('.sdmc-form__status');
      var preview = form.querySelector('.sdmc-form__preview');
      var endpoint = form.getAttribute('data-endpoint') || '';
      var attempted = false;
      if (submit) submit.disabled = false;               // disabled in HTML so no-JS users cannot post

      var date = form.querySelector('input[type="date"]');
      if (date) {
        var d = new Date();
        date.min = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
      }

      function labelText(field) {
        var label = form.querySelector('label[for="' + field.id + '"]');
        return label ? label.textContent.replace('*', '').replace(/\(optional\)/i, '').trim() : field.name;
      }
      function check(field) {
        var v = (field.value || '').trim();
        if (field.type === 'checkbox') return field.required && !field.checked ? 'Please confirm you agree before sending your request.' : '';
        if (field.required && !v) {
          return field.tagName === 'SELECT' ? 'Please select ' + labelText(field).toLowerCase() + '.' : 'Please enter your ' + labelText(field).toLowerCase() + '.';
        }
        if (!v) return '';
        if (field.name === 'fullName' && v.length < 2) return 'Please enter your full name.';
        if (field.type === 'email' && !EMAIL_RE.test(v)) return 'Enter a valid email address, for example name@company.lk.';
        if (field.type === 'tel' && (!PHONE_RE.test(v) || v.replace(/\D/g, '').length < 9)) return 'Enter a valid telephone number, for example 077 123 4567.';
        if (field.type === 'date' && field.min && v < field.min) return 'Please choose today or a future date.';
        return '';
      }
      function show(field, msg) {
        var err = document.getElementById(field.id + '-error');
        var wrap = field.closest('.sdmc-field');
        field.setAttribute('aria-invalid', msg ? 'true' : 'false');
        if (wrap) wrap.classList.toggle('sdmc-field--invalid', !!msg);
        if (err) err.innerHTML = msg ? '<i class="bi bi-exclamation-circle" aria-hidden="true"></i> ' + msg.replace(/</g, '&lt;') : '';
      }
      var fields = Array.prototype.slice.call(form.querySelectorAll('input, select, textarea')).filter(function (f) { return f.id; });

      // After a failed submit, re-check each field as the user edits it (input/change), not on blur:
      // blur-time validation shifts the layout mid-click when an error message disappears.
      fields.forEach(function (f) {
        var evt = f.type === 'checkbox' || f.tagName === 'SELECT' || f.type === 'date' ? 'change' : 'input';
        f.addEventListener(evt, function () {
          if (!attempted) return;
          var msg = check(f);
          // while typing, only clear errors; new errors are shown on the next submit
          if (!msg || f.getAttribute('aria-invalid') === 'true') show(f, msg);
        });
      });

      form.addEventListener('submit', function (e) {
        e.preventDefault();
        attempted = true;
        var problems = [];
        fields.forEach(function (f) {
          var msg = check(f);
          show(f, msg);
          if (msg) problems.push({ field: f, msg: msg });
        });
        if (status) status.textContent = '';
        if (problems.length) {
          if (summary) {
            var ul = summary.querySelector('ul');
            ul.innerHTML = '';
            problems.forEach(function (p) {
              var li = document.createElement('li');
              var a = document.createElement('a');
              a.href = '#' + p.field.id;
              a.textContent = p.msg;
              a.addEventListener('click', function (ev) { ev.preventDefault(); p.field.focus(); });
              li.appendChild(a);
              ul.appendChild(li);
            });
            summary.hidden = false;
            summary.focus();
          } else {
            problems[0].field.focus();
          }
          return;
        }
        if (summary) summary.hidden = true;

        if (!endpoint) {
          // No approved backend: do not send, do not pretend.
          if (status) status.textContent = 'Your request has not been sent. Online consultation requests are not connected yet — please call or e-mail us using the details shown.';
          if (preview) { preview.classList.add('is-highlighted'); preview.focus(); }
          return;
        }
        sendToEndpoint(form, endpoint, submit, status);
      });
    });
  }

  // Only reachable once an approved same-origin endpoint is configured (build-enforced).
  function sendToEndpoint(form, endpoint, submit, status) {
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = typeof v === 'string' ? v.trim() : v; });
    data.privacyAcknowledged = !!form.querySelector('[name="privacyAcknowledged"]:checked');
    data.source = 'web';
    submit.disabled = true;
    submit.setAttribute('aria-busy', 'true');
    status.textContent = 'Sending your request…';
    fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data), credentials: 'same-origin' })
      .then(function (res) { return res.json().catch(function () { return {}; }).then(function (body) { return { ok: res.ok, body: body }; }); })
      .then(function (r) {
        if (r.ok) {
          form.reset();
          status.textContent = 'Thank you. Your request has been received' + (r.body.reference ? ' (reference ' + r.body.reference + ')' : '') + '. This is not a confirmed appointment — our team will contact you to arrange a suitable time.';
        } else {
          status.textContent = 'Sorry, your request could not be sent. Please try again or contact us by phone or e-mail.';
        }
      })
      .catch(function () { status.textContent = 'Sorry, your request could not be sent. Please check your connection or contact us by phone or e-mail.'; })
      .then(function () { submit.disabled = false; submit.removeAttribute('aria-busy'); });
  }

  /* ---------------------------------------------------------- category filter (services page)
     Filter buttons are hidden in HTML and revealed here, so without JS every
     category stays visible and #category anchors still work. */
  function categoryFilters() {
    document.querySelectorAll('[data-sdmc-filter]').forEach(function (group) {
      var buttons = Array.prototype.slice.call(group.querySelectorAll('[data-filter]'));
      var sections = Array.prototype.slice.call(document.querySelectorAll('[data-category]'));
      var status = document.querySelector('[data-sdmc-filter-status]');
      group.hidden = false;
      function apply(value, announce) {
        var shown = 0;
        buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-filter') === value)); });
        sections.forEach(function (s) {
          var show = value === 'all' || s.getAttribute('data-category') === value;
          s.hidden = !show;
          if (show) shown += s.querySelectorAll('article').length;
        });
        if (status && announce) status.textContent = 'Showing ' + shown + (shown === 1 ? ' service' : ' services') + '.';
      }
      buttons.forEach(function (b) {
        b.addEventListener('click', function () { apply(b.getAttribute('data-filter'), true); });
      });
      // Arriving via a nav link such as services.html#tax (fresh load, or the dropdown used
      // while already on this page) pre-selects that category.
      function fromHash(announce) {
        var hash = window.location.hash.replace('#', '');
        if (hash && buttons.some(function (b) { return b.getAttribute('data-filter') === hash; })) apply(hash, announce);
      }
      fromHash(false);
      window.addEventListener('hashchange', function () { fromHash(true); });
    });
  }

  /* ---------------------------------------------------------- Knowledge Centre search + category filter */
  function knowledgeCentre() {
    var tools = document.querySelector('[data-sdmc-kc]');
    if (!tools) return;
    var input = tools.querySelector('input[type="search"]');
    var buttons = Array.prototype.slice.call(tools.querySelectorAll('[data-kc-cat]'));
    var items = Array.prototype.slice.call(document.querySelectorAll('[data-kc-item]'));
    var empty = document.querySelector('[data-kc-empty]');
    var status = tools.querySelector('[role="status"]');
    var category = 'all';
    tools.hidden = false;
    function update() {
      var q = (input.value || '').trim().toLowerCase();
      var shown = 0;
      items.forEach(function (it) {
        var ok = (category === 'all' || it.getAttribute('data-category') === category) &&
                 (!q || it.getAttribute('data-text').toLowerCase().indexOf(q) !== -1);
        it.hidden = !ok;
        if (ok) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
      if (status) status.textContent = shown + (shown === 1 ? ' article' : ' articles') + ' shown.';
    }
    var t;
    input.addEventListener('input', function () { clearTimeout(t); t = setTimeout(update, 150); });
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        category = b.getAttribute('data-kc-cat');
        buttons.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        update();
      });
    });
  }

  function init() {
    knowledgeCentre();
    categoryFilters();
    stickyHeader();
    mobileNav();
    desktopDropdowns();
    backToTop();
    accordions();
    consultationForms();
    reveal();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
