/* BroService DJ Equipment Rental — request form → WhatsApp + copy to Telegram. */
(function () {
  var form = document.getElementById('djForm');
  if (!form) return;
  var res = document.getElementById('djResult');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = (v || '').toString().trim(); });
    if (!data.name || !data.whatsapp) {
      var el = form.querySelector('input[name="name"]'); if (el) el.focus();
      return;
    }
    var tpl = form.getAttribute('data-template') || 'DJ request: {name}';
    var msg = tpl.replace(/\{(\w+)\}/g, function (_, k) { return data[k] || '—'; });
    var url = 'https://wa.me/66808705704?text=' + encodeURIComponent(msg);
    try { window.open(url, '_blank', 'noopener'); } catch (err) {}
    if (res) {
      res.hidden = false; res.textContent = '';
      var p = document.createElement('p'); p.textContent = form.getAttribute('data-sent') || 'Request ready.';
      res.appendChild(p);
      var ta = document.createElement('textarea'); ta.value = msg; ta.readOnly = true; res.appendChild(ta);
      var copy = document.createElement('button'); copy.type = 'button'; copy.className = 'yg-btn yg-btn-ghost'; copy.textContent = '⧉';
      copy.addEventListener('click', function () { try { document.execCommand('copy'); } catch (e) {} if (navigator.clipboard) navigator.clipboard.writeText(msg).catch(function(){}); copy.textContent = '✓'; setTimeout(function(){copy.textContent='⧉';},1500); });
      res.appendChild(copy);
      var tg = document.createElement('a'); tg.href = 'https://t.me/BroService_kpg_bot'; tg.target = '_blank'; tg.rel = 'noopener'; tg.className = 'yg-btn yg-btn-wa'; tg.textContent = '✈️ Telegram'; tg.style.marginLeft = '8px'; res.appendChild(tg);
      res.scrollIntoView({behavior:'smooth', block:'center'});
    }
  });
})();
