// The Little Green Pod by.LaurenEmily site script. Progressive enhancement only: every page works without it.

// Phone menu: show and hide, keep aria-expanded in step, close on Escape or a tap outside the header.
(function () {
  var toggle = document.querySelector('.site-header__actions .nav-toggle');
  var menu = document.getElementById('mobile-menu');
  if (!toggle || !menu) return;
  var label = toggle.querySelector('.nav-toggle__label');

  function setOpen(open) {
    toggle.setAttribute('aria-expanded', String(open));
    menu.hidden = !open;
    if (label) label.textContent = open ? 'Close' : 'Menu';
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

  // The menu floats over the page, so a tap on the page behind it closes it
  document.addEventListener('click', function (e) {
    if (toggle.getAttribute('aria-expanded') === 'true' && !e.target.closest('.site-header')) {
      setOpen(false);
    }
  });
})();

// Contact form: check required fields, then send to the form service without leaving the page.
(function () {
  var form = document.querySelector('[data-contact-form]');
  if (!form) return;
  var success = document.getElementById('form-success');
  var failure = document.getElementById('form-failure');
  var button = form.querySelector('button[type="submit"]');

  function showError(field, message) {
    var wrap = field.closest('.field');
    var error = wrap.querySelector('.field__error');
    wrap.classList.add('field--invalid');
    field.setAttribute('aria-invalid', 'true');
    error.textContent = message;
    error.hidden = false;
  }

  function clearError(field) {
    var wrap = field.closest('.field');
    var error = wrap.querySelector('.field__error');
    wrap.classList.remove('field--invalid');
    field.removeAttribute('aria-invalid');
    error.hidden = true;
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    success.hidden = true;
    failure.hidden = true;

    var firstInvalid = null;
    form.querySelectorAll('[required]').forEach(function (field) {
      clearError(field);
      var value = field.value.trim();
      var message = '';
      if (!value) message = field.getAttribute('data-required-message');
      else if (field.type === 'email' && !field.checkValidity()) message = 'Please check your email address, it looks incomplete.';
      if (message) {
        showError(field, message);
        if (!firstInvalid) firstInvalid = field;
      }
    });
    if (firstInvalid) { firstInvalid.focus(); return; }

    // Until the form service is set up, say so plainly instead of pretending to send.
    if (form.action.indexOf('YOUR_FORM_ID') !== -1) {
      failure.hidden = false;
      failure.focus();
      return;
    }

    button.disabled = true;
    button.textContent = 'Sending';
    fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
      .then(function (res) {
        if (!res.ok) throw new Error('Send failed');
        form.reset();
        success.hidden = false;
        success.focus();
      })
      .catch(function () {
        failure.hidden = false;
        failure.focus();
      })
      .finally(function () {
        button.disabled = false;
        button.textContent = 'Send message';
      });
  });
})();

/* Photos beside text slide in from the screen edge as you scroll down.
   They start part of the way in, only ever move forwards, and stay where
   they are when you scroll back up. Without JavaScript, or with reduced
   motion switched on, they simply sit in place. */
(function () {
  var items = document.querySelectorAll('.half__media');
  if (!items.length || !window.requestAnimationFrame) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var START = 40;      // how far out each photo starts, as a % of its width
  var DISTANCE = 0.7;  // fraction of the screen height to scroll for a full slide

  var photos = Array.prototype.map.call(items, function (el) {
    return { el: el, dir: el.closest('.half--media-left') ? -1 : 1, progress: -1 };
  });

  function update() {
    var vh = window.innerHeight;
    photos.forEach(function (photo) {
      if (photo.progress >= 1) return;
      var top = photo.el.getBoundingClientRect().top;
      var p = Math.min(1, Math.max(0, (vh - top) / (vh * DISTANCE)));
      if (p <= photo.progress) return;          // never slide back out
      photo.progress = p;
      var eased = 1 - Math.pow(1 - p, 2);
      photo.el.style.setProperty('--slide', ((1 - eased) * START * photo.dir).toFixed(2) + '%');
    });
  }

  var queued = false;
  function onScroll() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(function () { queued = false; update(); });
  }

  document.documentElement.classList.add('js-slide');
  update();
  // Smooth the movement only after the starting positions are set
  requestAnimationFrame(function () { document.documentElement.classList.add('js-slide-ready'); });
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
})();

/* The floating header fills with deep sage once the page has scrolled */
(function () {
  var header = document.querySelector('.site-header');
  if (!header) return;
  var queued = false;
  function update() {
    queued = false;
    header.classList.toggle('is-scrolled', window.scrollY > 8);
  }
  update();
  window.addEventListener('scroll', function () {
    if (!queued) { queued = true; requestAnimationFrame(update); }
  }, { passive: true });
})();

/* A link to a question (faq.html#first-visit) opens that answer */
(function () {
  function openTarget() {
    var id = decodeURIComponent(location.hash.slice(1));
    var el = id && document.getElementById(id);
    if (el && el.tagName === 'DETAILS') { el.open = true; el.scrollIntoView(); }
  }
  openTarget();
  window.addEventListener('hashchange', openTarget);
})();

/* The floating header steps aside while the big footer logo is on screen */
(function () {
  var header = document.querySelector('.site-header');
  var logo = document.querySelector('.site-footer__logo');
  if (!header || !logo || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (entries) {
    header.classList.toggle('is-away', entries[0].isIntersecting);
  }, { rootMargin: '0px 0px -25% 0px' }).observe(logo);
})();
