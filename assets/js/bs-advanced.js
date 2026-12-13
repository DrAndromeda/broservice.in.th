document.addEventListener('DOMContentLoaded', function() {
  // 1. Floating CTA injection — DISABLED (Kim 2026-12-14 screenshot: duplicate bar with WRONG contacts t.me/BroService_bot / wa.me/66990000000 covered content on mobile; canonical bar is .sticky-cta-bar with @BroService_kpg_bot / +66808705704)
  if (false && !document.querySelector('.bs-floating-cta')) {
    const cta = document.createElement('div');
    cta.className = 'bs-floating-cta';
    cta.innerHTML = `
      <a href="https://t.me/BroService_bot" target="_blank" class="bs-cta-btn telegram" title="Telegram">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm4.64 6.8c-.15 1.58-.8 5.42-1.13 7.19-.14.75-.42 1-.68 1.03-.58.05-1.02-.38-1.58-.75-.88-.58-1.38-.94-2.23-1.5-.99-.65-.35-1.01.22-1.59.15-.15 2.71-2.48 2.76-2.69.01-.03.01-.14-.07-.2-.08-.06-.19-.04-.27-.02-.12.03-1.99 1.27-5.62 3.72-.53.36-1.01.54-1.44.53-.47-.02-1.37-.26-2.03-.48-.82-.27-1.47-.42-1.42-.88.03-.25.38-.51 1.05-.78 4.11-1.79 6.85-2.97 8.22-3.55 3.91-1.67 4.72-1.96 5.24-1.97.12 0 .39.03.56.17.15.12.19.28.21.4-.01.07.01.29-.02.48z"/></svg>
      </a>
      <a href="https://wa.me/66990000000" target="_blank" class="bs-cta-btn whatsapp" title="WhatsApp">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981zm11.387-5.464c-.074-.124-.272-.198-.57-.347-.297-.149-1.758-.868-2.031-.967-.272-.099-.47-.149-.669.149-.198.297-.768.967-.941 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.462-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.521.151-.172.2-.296.3-.495.099-.198.05-.372-.025-.521-.075-.148-.669-1.611-.916-2.206-.242-.579-.487-.501-.669-.51l-.57-.01c-.198 0-.52.074-.792.372s-1.04 1.016-1.04 2.479 1.065 2.876 1.213 3.074c.149.198 2.095 3.2 5.076 4.487.709.306 1.263.489 1.694.626.712.226 1.36.194 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.695.248-1.29.173-1.414z"/></svg>
      </a>
    `;
    document.body.appendChild(cta);
  }

  // 2. Instant Search for Info Hub
  const hubGrid = document.getElementById('infohub-grid');
  if (hubGrid && !document.getElementById('instant-search-input')) {
    const container = hubGrid.parentElement;
    const searchBox = document.createElement('div');
    searchBox.className = 'infohub-search-box';
    searchBox.innerHTML = `<input type="text" id="instant-search-input" placeholder="Search guides by keyword, island topic, service... (виза, вода, жилье, taxi)">`;
    container.insertBefore(searchBox, hubGrid);

    const input = document.getElementById('instant-search-input');
    const cards = hubGrid.querySelectorAll('.info-card');

    input.addEventListener('input', function(e) {
      const q = e.target.value.toLowerCase().trim();
      cards.forEach(card => {
        const text = (card.getAttribute('data-search') || '') + ' ' + card.innerText.toLowerCase();
        if (!q || text.includes(q)) {
          card.style.display = '';
        } else {
          card.style.display = 'none';
        }
      });
    });
  }

  // 3. Water & Cleaning Calculators injection if placeholders exist
  const waterCalc = document.getElementById('bs-water-calculator');
  if (waterCalc) {
    waterCalc.innerHTML = `
      <div class="bs-calc-box">
        <h3>💧 Water Delivery Calculator</h3>
        <div class="bs-calc-row">
          <div class="bs-calc-field">
            <label>Bottles (19.9L):</label>
            <input type="number" id="calc-water-qty" value="2" min="1" max="20">
          </div>
          <div class="bs-calc-field">
            <label>Frequency:</label>
            <select id="calc-water-freq">
              <option value="1">One-time delivery</option>
              <option value="4" selected>Weekly subscription (4 times/mo)</option>
            </select>
          </div>
        </div>
        <div class="bs-calc-result" id="calc-water-total">Total: 300 THB</div>
        <a href="https://t.me/BroService_bot" target="_blank" class="bs-calc-btn" id="calc-water-cta">Order in Telegram in 1 click →</a>
      </div>
    `;
    const qtyInput = document.getElementById('calc-water-qty');
    const freqSelect = document.getElementById('calc-water-freq');
    const totalDiv = document.getElementById('calc-water-total');
    const ctaBtn = document.getElementById('calc-water-cta');

    function updateWater() {
      const qty = parseInt(qtyInput.value) || 1;
      const freq = parseInt(freqSelect.value) || 1;
      const pricePerBottle = 150; // standard 150 THB
      const total = qty * pricePerBottle * (freq === 4 ? 4 : 1);
      totalDiv.innerText = `Total: ${total} THB ${freq === 4 ? '/ month' : ''}`;
      ctaBtn.href = `https://t.me/BroService_bot?text=Hello!%20I%20want%20to%20order%20${qty}%20water%20bottles%20(${freq === 4 ? 'weekly' : 'one-time'}).%20Total:%20${total}%20THB`;
    }
    qtyInput.addEventListener('input', updateWater);
    freqSelect.addEventListener('change', updateWater);
    updateWater();
  }
});
