/* Meniu, kainos skaičiuoklė, formos ir įvykiai statistikai */
(function () {
  "use strict";
  var d = document, w = window, root = d.documentElement;
  var qs = function (s, c) { return (c || d).querySelector(s); };
  var qsa = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* ---------- Statistika (žr. consent.js: veikia tik gavus sutikimą) ---------- */
  function track(name, data) { if (w.AI) w.AI.event(name, data); }
  /* Įvykis, kurį reikia užskaityti jau kitame puslapyje */
  function later(name, data) {
    if (!w.AI || !w.AI.stats()) return;
    try { sessionStorage.setItem("ai_event", JSON.stringify({ n: name, d: data })); } catch (e) {}
  }
  try {
    var wait = JSON.parse(sessionStorage.getItem("ai_event") || "null");
    if (wait) { sessionStorage.removeItem("ai_event"); track(wait.n, wait.d); }
  } catch (e) {}
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href*='facebook.com'],a[href*='instagram.com']");
    if (a) track("click_social", {});
  });

  /* ---------- Meniu ---------- */
  var burger = qs(".burger"), nav = qs("#nav");
  function menu(open) {
    root.classList.toggle("nav-open", open);
    burger.setAttribute("aria-expanded", String(open));
    burger.textContent = open ? "Uždaryti" : "Meniu";
  }
  if (burger) {
    burger.addEventListener("click", function () { menu(!root.classList.contains("nav-open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) menu(false); });
    d.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && root.classList.contains("nav-open")) { menu(false); burger.focus(); }
    });
  }

  /* ---------- Kainos skaičiuoklė ----------
     Vilnius ir 25 km aplink: bazinė kaina. Toliau +50 € už kiekvieną pradėtą 100 km, į vieną pusę. */
  function norm(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").trim(); }
  function extra(km) { return km <= 25 ? 0 : 50 * Math.ceil((km - 25) / 100); }
  qsa("[data-calc]").forEach(function (box) {
    var places = JSON.parse(qs("#places").textContent);
    var svc = qs("[name=calc-service]", box), city = qs("[name=calc-city]", box);
    var out = qs("[data-price]", box), info = qs("[data-info]", box), go = qs("[data-order]", box);
    var sent = "", timer = 0;
    function render() {
      var o = svc.options ? svc.options[svc.selectedIndex] : svc;
      var base = +o.getAttribute("data-base"), key = norm(city.value), hit = null;
      if (key) places.forEach(function (p) { if (norm(p[0]) === key) hit = p; });
      var add = hit ? extra(hit[1]) : 0;
      out.textContent = (base + add) + " €";
      if (!key) info.textContent = "Įrašykite miestą ir pamatysite kainą su kelione.";
      else if (!hit) info.textContent = "Tokios vietovės sąraše nėra. Įrašykite artimiausią miestą arba atsiųskite užklausą, kainą patikslinsime.";
      else if (!add) info.textContent = hit[0] + ": kelionė į kainą jau įskaičiuota.";
      else info.textContent = hit[0] + ", apie " + hit[1] + " km nuo Vilniaus: " + base + " € patikra ir " + add + " € kelionė.";
      clearTimeout(timer);
      if (hit && sent !== o.value + hit[0]) timer = setTimeout(function () {
        sent = o.value + hit[0];
        track("calculate_price", { service: o.value, city: hit[0], value: base + add });
      }, 1200);
      go.href = go.getAttribute("data-href") + "?paslauga=" + encodeURIComponent(o.value) + (hit ? "&miestas=" + encodeURIComponent(hit[0]) : "") + "#uzklausa";
    }
    svc.addEventListener("change", render);
    city.addEventListener("input", render);
    render();
  });

  /* ---------- Formos ---------- */
  var q; try { q = new URLSearchParams(w.location.search); } catch (e) { q = null; }
  qsa("form[data-ajax]").forEach(function (form) {
    var ts = qs("[name=ts]", form); if (ts) ts.value = Math.floor(Date.now() / 1000);
    if (q) {
      var s = qs("[name=service]", form), c = qs("[name=city]", form);
      if (s && q.get("paslauga")) qsa("option", s).forEach(function (o) { if (o.value === q.get("paslauga")) s.value = o.value; });
      if (c && q.get("miestas")) c.value = q.get("miestas").slice(0, 100);
    }
    var src = qs("[name=source]", form);
    if (src && w.AI && w.AI.source) src.value = w.AI.source();
    function done() {
      if (!lead) return later("contract_withdrawal", {});
      var name = qs("[name=service]", form).value, price = { "Vieno automobilio patikra": 150, "Trijų automobilių patikra": 300, "Automobilio parinkimas": 500 };
      later("generate_lead", { service: name, city: qs("[name=city]", form).value.slice(0, 60) || undefined, value: price[name] || 150 });
    }
    var status = qs("[role=status]", form), btn = qs("[type=submit]", form), label = btn.textContent;
    function say(t) { status.textContent = t; status.hidden = false; }
    if (q && q.get("klaida")) say("Išsiųsti nepavyko. Patikrinkite laukus ir bandykite dar kartą.");
    var lead = qs("[name=form]", form).value === "uzklausa";
    if (lead) form.addEventListener("input", function first() { form.removeEventListener("input", first); track("lead_form_start", {}); });
    form.addEventListener("submit", function (e) {
      if (!w.fetch) return;
      e.preventDefault();
      btn.disabled = true; btn.textContent = "Siunčiama…"; status.hidden = true;
      fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
        .then(function (r) { return r.json(); })
        .then(function (r) {
          if (r.ok) { done(); w.location.href = form.getAttribute("data-next"); return; }
          throw new Error(r.error || "");
        })
        .catch(function (err) {
          btn.disabled = false; btn.textContent = label;
          if (lead) track("lead_form_error", {});
          say(err && err.message && !/JSON|fetch|network|token/i.test(err.message) ? err.message : "Išsiųsti nepavyko. Bandykite dar kartą arba susisiekite kitu būdu.");
        });
    });
  });

  /* ---------- Sutarties atsisakymas: antras žingsnis ---------- */
  var wd = qs("[data-withdraw]");
  if (wd) {
    var one = qs("[data-step1]", wd), two = qs("[data-step2]", wd), next = qs("[data-next-step]", wd), back = qs("[data-back]", wd);
    two.hidden = true; next.hidden = false;
    next.addEventListener("click", function () {
      var bad = qsa("input[required]", one).filter(function (i) { return !i.checkValidity(); })[0];
      if (bad) { bad.reportValidity(); return; }
      qsa("[data-echo]", two).forEach(function (el) { el.textContent = qs("[name=" + el.getAttribute("data-echo") + "]", one).value; });
      one.hidden = true; two.hidden = false; qs("h2", two).focus();
    });
    back.addEventListener("click", function () { two.hidden = true; one.hidden = false; qs("input:not([type=hidden])", one).focus(); });
  }
})();
