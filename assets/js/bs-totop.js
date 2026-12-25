/* BroService — shared back-to-top button for pages without bs-agency2.js.
   Uses the same #bs-totop button and styling as the agency script. */
(function () {
  if (document.getElementById('bs-totop') || document.querySelector('.toTopBtn')) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var top = document.createElement('button');
  top.id = 'bs-totop';
  top.type = 'button';
  top.title = '↑';
  top.setAttribute('aria-label', 'Back to top');
  top.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>';
  top.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  });
  document.body.appendChild(top);
  function onScroll() {
    top.classList.toggle('is-on', window.scrollY > 900);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
