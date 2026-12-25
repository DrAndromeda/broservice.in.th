/* BroService water-well process animation.
   Minimal, dependency-free: cycles the 5 stages (survey → drilling → casing →
   pump → running water) when the section is visible. Click/hover a stage to
   jump to it. Respects prefers-reduced-motion (shows all stages static). */
(function () {
  var sections = [].slice.call(document.querySelectorAll('[data-wc-flow]'));
  if (!sections.length) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  sections.forEach(function (sec) {
    var steps = [].slice.call(sec.querySelectorAll('.wc-flow-step'));
    if (!steps.length) return;

    function apply(stage, fromUser) {
      sec.setAttribute('data-stage', String(stage));
      steps.forEach(function (li, i) {
        li.classList.toggle('is-active', i === stage - 1);
      });
      sec.__stage = stage;
    }

    if (reduce) {
      // static: expose all stages without dimming the steps
      steps.forEach(function (li) { li.classList.add('is-active'); });
      sec.setAttribute('data-stage', '5');
      return;
    }

    apply(1);
    var timer = null;
    var visible = false;

    function next() {
      var s = sec.__stage || 1;
      apply(s >= steps.length ? 1 : s + 1);
    }
    function start() {
      if (timer || visible === false) return;
      timer = window.setInterval(next, 2600);
    }
    function stop() {
      if (!timer) return;
      window.clearInterval(timer);
      timer = null;
    }

    steps.forEach(function (li, i) {
      li.addEventListener('click', function () { stop(); apply(i + 1); start(); });
      li.addEventListener('pointerdown', function () { stop(); apply(i + 1); start(); });
      li.addEventListener('mouseenter', function () { stop(); apply(i + 1); });
      li.addEventListener('mouseleave', function () { start(); });
    });

    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          visible = e.isIntersecting;
          if (visible) { apply(sec.__stage || 1); start(); } else stop();
        });
      }, { threshold: 0.05, rootMargin: '0px 0px -5% 0px' });
      io.observe(sec);
    } else {
      visible = true; start();
    }

    document.addEventListener('visibilitychange', function () {
      if (document.hidden) stop(); else start();
    });
  });
})();
