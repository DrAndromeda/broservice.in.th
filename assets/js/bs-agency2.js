/* BroService — agency pass behaviour (2026-12-10, from 4-20.com.ua Base.astro).
   Sticky header shadow, reading progress, back-to-top, pointer spotlight on
   cards, count-up for stats below the fold. All motion respects
   prefers-reduced-motion. Plain script (CSP inline-script-src 'unsafe-inline'
   allows it; external file avoids inline-hash churn). */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- sticky header shadow --- */
  var headers = document.querySelectorAll('header.site-header, .header-content');

  /* --- reading progress + back-to-top --- */
  var bar = document.createElement('div');
  bar.id = 'bs-progress'; bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  var top = document.createElement('button');
  top.id = 'bs-totop'; top.type = 'button';
  top.title = '↑'; top.setAttribute('aria-label', 'Back to top');
  top.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>';
  top.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  });
  document.body.appendChild(top);

  var ticking = false;
  function onScroll() {
    ticking = false;
    var y = window.scrollY;
    headers.forEach(function (h) { h.classList.toggle('is-scrolled', y > 8); });
    top.classList.toggle('is-on', y > 900);
    var doc = document.documentElement;
    var total = doc.scrollHeight - window.innerHeight;
    var p = total > 0 ? Math.min(1, Math.max(0, y / total)) : 0;
    bar.style.transform = 'scaleX(' + Math.max(p, total > 0 ? 0.035 : 0) + ')';
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; window.requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();

  /* --- pointer spotlight on navigational cards --- */
  if (window.matchMedia('(hover: hover)').matches) {
    document.addEventListener('pointermove', function (e) {
      var t = e.target;
      var c = t && t.closest ? t.closest('.block-1, .ps-card, .bs-service-card, .card-link, .spot') : null;
      if (!c) return;
      var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      c.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }

  /* --- count-up stats (only elements starting below the fold) --- */
  function countUp(el) {
    var raw = el.textContent.trim();
    var m = raw.match(/^([^\d]*)([\d][\d.,]*)(.*)$/);
    if (!m) return;
    var prefix = m[1], numStr = m[2], suffix = m[3] || '';
    var target = parseFloat(numStr.replace(/[^\d.]/g, ''));
    if (!isFinite(target)) return;
    el.classList.add('bs-counted');
    if (reduce) { el.textContent = raw; return; }
    var dur = 1100, t0 = null;
    function fmt(v) {
      var s = (numStr.indexOf('.') >= 0 && (numStr.split('.')[1] || '').length > 0)
        ? v.toFixed((numStr.split('.')[1] || '').length)
        : String(Math.round(v));
      return prefix + s + suffix;
    }
    function step(ts) {
      if (!t0) t0 = ts;
      var k = Math.min(1, (ts - t0) / dur);
      var eased = 1 - Math.pow(1 - k, 3);
      el.textContent = fmt(target * eased);
      if (k < 1) window.requestAnimationFrame(step);
      else el.textContent = raw; /* restore exact authored text (24/7, #1, 100%…) */
    }
    el.textContent = fmt(0);
    window.requestAnimationFrame(step);
  }
  var statEls = document.querySelectorAll('.infographic-stats .text-3xl, .bs-stat-num, .stat-num');
  if (statEls.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { countUp(en.target); io.unobserve(en.target); }
      });
    }, { threshold: 0.35 });
    statEls.forEach(function (el) {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.95) return; /* visible at load: leave as-is */
      io.observe(el);
    });
  }
})();

/* Infographics: reveal SVG bars when chart scrolls into view.
   NOTE: 'reduce' lives inside the agency IIFE above, so re-derive it here. */
(function(){
  var figs=document.querySelectorAll('.bs-infographic');
  if(!figs.length) return;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduceMotion || !('IntersectionObserver' in window)){figs.forEach(function(f){f.classList.add('on')});return;}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target);}})},{threshold:.25});
  figs.forEach(function(f){io.observe(f)});
})();
