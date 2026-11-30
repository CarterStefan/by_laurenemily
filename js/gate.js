/* Preview password gate. REMOVE BEFORE LAUNCH (see README).
   Loaded in <head> on every page, before the stylesheets. Until the right
   password is entered, components.css hides everything except this form.
   Only a SHA-256 hash of the password is stored here, not the password.
   This keeps out visitors and search engines while the site is a preview.
   It is not real security: the pages are still public files, so nothing
   private should go on the site while it relies on this. */
(function () {
  var HASH = 'dd6d2a930329c3e7de616a905f5a207d4e581e746f3b106c16177630480fb809';
  var KEY = 'tlgp-preview';
  var root = document.documentElement;

  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  if (stored() === HASH) { root.classList.add('gate-open'); return; }

  function sha256(text) {
    return crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)).then(function (buf) {
      return Array.prototype.map.call(new Uint8Array(buf), function (b) {
        return ('0' + b.toString(16)).slice(-2);
      }).join('');
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    var gate = document.createElement('main');
    gate.className = 'gate';
    gate.innerHTML =
      '<form class="gate__card" novalidate>' +
        '<p class="wordmark"><span class="wordmark__name">The Little Green Pod</span> ' +
        '<span class="wordmark__by">by.<i>L</i>aurenEmily</span></p>' +
        '<h1 class="gate__title">This site is a preview</h1>' +
        '<p class="gate__lead">Please enter the password you were sent to have a look around.</p>' +
        '<div class="field">' +
          '<label for="gate-password">Password</label>' +
          '<input class="input" id="gate-password" type="password" autocomplete="current-password" required>' +
          '<p class="field__error" id="gate-error" role="alert" hidden>That password doesn\'t match. Please try again.</p>' +
        '</div>' +
        '<button class="btn" type="submit">Enter</button>' +
      '</form>';
    document.body.insertBefore(gate, document.body.firstChild);

    var form = gate.querySelector('form');
    var input = gate.querySelector('input');
    var error = gate.querySelector('.field__error');
    input.focus();

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!window.crypto || !crypto.subtle) {
        error.textContent = 'Please open the site over https to enter the password.';
        error.hidden = false;
        return;
      }
      sha256(input.value.trim()).then(function (hash) {
        if (hash !== HASH) {
          error.hidden = false;
          input.setAttribute('aria-invalid', 'true');
          input.setAttribute('aria-describedby', 'gate-error');
          input.select();
          return;
        }
        try { localStorage.setItem(KEY, HASH); } catch (err) { /* remembered for this page only */ }
        gate.remove();
        root.classList.add('gate-open');
        var main = document.getElementById('main');
        if (main) { main.setAttribute('tabindex', '-1'); main.focus({ preventScroll: true }); }
      });
    });
  });
})();
