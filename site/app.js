(function () {
  const dataEl = document.getElementById("campaign-data");
  if (!dataEl) return;
  const data = JSON.parse(dataEl.textContent);

  const fmtEUR = (val) =>
    new Intl.NumberFormat("en-IE", {
      style: "currency",
      currency: "EUR",
      maximumFractionDigits: 0,
    }).format(val);

  // 1. Headline metrics strip
  const metrics = [
    { value: "€8.50M", label: "SS27 Campaign Investment" },
    { value: "€29.75M", label: "Attributed Revenue Target (3.5×)" },
    { value: `${data.markets.total_salons} Houses`, label: "European Private Client Salons" },
    { value: data.markets.total_target_slots.toLocaleString("en-IE"), label: "Target VIC Appointments (34% Conv.)" },
  ];
  document.getElementById("headline-metrics").innerHTML = metrics
    .map(
      (m) => `
      <div class="metric-item">
        <div class="metric-value">${m.value}</div>
        <div class="metric-label">${m.label}</div>
      </div>`
    )
    .join("");

  // 2. Editorial Visual Grid
  document.getElementById("visual-grid").innerHTML = data.campaign.visuals
    .map(
      (v) => `
      <figure class="visual-card" style="margin:0;">
        <img src="${v.file}" alt="${v.title}" loading="lazy" />
        <figcaption class="visual-meta">
          <h3>${v.title}</h3>
          <p>${v.caption}</p>
        </figcaption>
      </figure>`
    )
    .join("");

  // 3. Colorway Swatches
  const swatchRow = document.getElementById("swatch-row");
  const swatchDetail = document.getElementById("swatch-detail");
  const renderSwatch = (index) => {
    const c = data.campaign.colorways[index];
    swatchDetail.innerHTML = `
      <p class="eyebrow">SS27 Leather Finish</p>
      <h3>${c.name}</h3>
      <p><strong>Tone:</strong> ${c.description}</p>
      <p><strong>Hardware:</strong> ${c.hardware}</p>
      <p><strong>Distribution:</strong> ${c.allocation}</p>
    `;
    [...swatchRow.querySelectorAll(".swatch-btn")].forEach((btn, i) => {
      btn.classList.toggle("active", i === index);
    });
  };
  swatchRow.innerHTML = data.campaign.colorways
    .map(
      (c, i) => `
      <button type="button" class="swatch-btn ${i === 0 ? "active" : ""}" data-idx="${i}">
        <span class="swatch-chip" style="background:${c.swatch};"></span>
        <span class="swatch-name">${c.name}</span>
      </button>`
    )
    .join("");
  swatchRow.addEventListener("click", (e) => {
    const btn = e.target.closest(".swatch-btn");
    if (btn) renderSwatch(Number(btn.dataset.idx));
  });
  renderSwatch(0);

  // 4. European Market Tabs
  const marketTabs = document.getElementById("market-tabs");
  const marketCard = document.getElementById("market-card");
  const renderMarket = (code) => {
    const m = data.markets.markets.find((item) => item.code === code) || data.markets.markets[0];
    marketCard.innerHTML = `
      <div>
        <p class="eyebrow">Tier ${m.tier} · ${m.language} · ${fmtEUR(m.budget_eur)} (${m.share_pct}% Share)</p>
        <div class="market-headline">${m.hero_headline}</div>
        <p class="market-invite">${m.invitation_line}</p>
        <p><strong>Cultural Anchor:</strong> ${m.cultural_hook}</p>
        <p style="margin-bottom:4px;"><strong>Tier-1 Editorial Partners:</strong></p>
        <div class="pill-list">${m.print_partners.map((p) => `<span class="pill">${p}</span>`).join("")}</div>
      </div>
      <div>
        <p class="eyebrow">Private Salon Schedule</p>
        <div class="salon-list">
          ${m.salons
            .map(
              (s) => `
              <div class="salon-item">
                <strong>${s.city}</strong>
                <span>${s.house}</span>
                <span>${s.dates} (${s.weeks}) · ${s.slots} appointment slots</span>
              </div>`
            )
            .join("")}
        </div>
      </div>
    `;
    [...marketTabs.querySelectorAll(".market-tab")].forEach((tab) => {
      tab.classList.toggle("active", tab.dataset.code === m.code);
    });
  };
  marketTabs.innerHTML = data.markets.markets
    .map(
      (m, idx) =>
        `<button type="button" class="market-tab ${idx === 0 ? "active" : ""}" data-code="${m.code}">${m.name} (${m.share_pct}%)</button>`
    )
    .join("");
  marketTabs.addEventListener("click", (e) => {
    const tab = e.target.closest(".market-tab");
    if (tab) renderMarket(tab.dataset.code);
  });
  renderMarket(data.markets.markets[0].code);

  // 5. Budget Bars Toggle
  const budgetBars = document.getElementById("budget-bars");
  const renderBudget = (view) => {
    const items =
      view === "markets"
        ? data.budget.market_allocations.map((m) => ({
            name: m.market,
            amount: m.amount_eur,
            pct: m.share_pct,
            focus: `${m.code} regional salon, print, and clienteling investment`,
          }))
        : data.budget.pillars.map((p) => ({
            name: p.name,
            amount: p.amount_eur,
            pct: p.share_pct,
            focus: p.focus,
          }));
    const maxPct = Math.max(...items.map((x) => x.pct));
    budgetBars.innerHTML = items
      .map(
        (item) => `
        <div>
          <div class="bar-row-top">
            <span class="bar-title">${item.name}</span>
            <span class="bar-meta">${fmtEUR(item.amount)} · ${item.pct.toFixed(1)}%</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill" style="width:${(item.pct / maxPct) * 100}%"></div>
          </div>
          <p class="bar-focus">${item.focus}</p>
        </div>`
      )
      .join("");
  };
  document.querySelectorAll(".toggle-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".toggle-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderBudget(btn.dataset.view);
    });
  });
  renderBudget("pillars");

  // 6. 24-Week SS27 Calendar
  const track = document.getElementById("timeline-track");
  const phaseDetail = document.getElementById("phase-detail");
  const renderPhase = (idx) => {
    const p = data.calendar.phases[idx];
    phaseDetail.innerHTML = `
      <p class="eyebrow">Phase ${p.id} · Weeks ${p.week_start}–${p.week_end} · ${p.dates}</p>
      <h3>${p.name}</h3>
      <p>${p.objective}</p>
      <ul>${p.deliverables.map((d) => `<li>${d}</li>`).join("")}</ul>
    `;
    [...track.querySelectorAll(".phase-btn")].forEach((btn, i) => {
      btn.classList.toggle("active", i === idx);
    });
  };
  track.innerHTML = data.calendar.phases
    .map(
      (p, i) => `
      <button type="button" class="phase-btn ${i === 0 ? "active" : ""}" data-idx="${i}">
        <span class="phase-weeks">W${p.week_start}–W${p.week_end}</span>
        <span class="phase-name">${p.name}</span>
      </button>`
    )
    .join("");
  track.addEventListener("click", (e) => {
    const btn = e.target.closest(".phase-btn");
    if (btn) renderPhase(Number(btn.dataset.idx));
  });
  renderPhase(0);

  // 7. Revenue Bridge & KPI Grid
  document.getElementById("revenue-bridge").innerHTML = data.kpis.revenue_bridge
    .map(
      (item) => `
      <div class="bridge-card">
        <span class="kpi-cat">Attributed Revenue Stream</span>
        <div class="bridge-val">${fmtEUR(item.amount_eur)}</div>
        <div class="kpi-metric">${item.stream}</div>
      </div>`
    )
    .join("");

  document.getElementById("kpi-grid").innerHTML = data.kpis.scorecard
    .map(
      (k) => `
      <div class="kpi-card">
        <div class="kpi-cat">${k.category}</div>
        <div class="kpi-target">${k.target}</div>
        <div class="kpi-metric">${k.metric}</div>
        <div class="kpi-note">${k.note}</div>
      </div>`
    )
    .join("");

  // 8. Dossier Reader
  const nav = document.getElementById("dossier-nav");
  const content = document.getElementById("dossier-content");
  const renderDoc = (idx) => {
    const d = data.docs[idx];
    content.innerHTML = d.html;
    [...nav.querySelectorAll(".doc-btn")].forEach((btn, i) => {
      btn.classList.toggle("active", i === idx);
    });
  };
  nav.innerHTML = data.docs
    .map(
      (d, i) => `
      <button type="button" class="doc-btn ${i === 0 ? "active" : ""}" data-idx="${i}">
        <span>${d.id}</span> ${d.title}
      </button>`
    )
    .join("");
  nav.addEventListener("click", (e) => {
    const btn = e.target.closest(".doc-btn");
    if (btn) renderDoc(Number(btn.dataset.idx));
  });
  renderDoc(0);
})();
