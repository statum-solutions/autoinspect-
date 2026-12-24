/* Meniu, lupa, peršvietimas, miestų pasirinkimas, skaičiuoklė, formos ir įvykiai statistikai */
(function () {
  "use strict";
  var d = document, w = window, root = d.documentElement, L = root.lang;
  var qs = function (s, c) { return (c || d).querySelector(s); };
  var qsa = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var still = w.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;

  var T = {
    lt: {
      start: "Pasirinkite miestą ir pamatysite kainą su kelione.", inc: "{c}: kelionė į kainą jau įskaičiuota.",
      far: "{c}, apie {k} km nuo Vilniaus: {b} € patikra ir {a} € kelionė.", deal: "Sutartinė kaina",
      other: "Panašu, kad „{c}“ ne Lietuvoje. Kaina sutartinė, palikite numerį ir susisieksime. Mažas Lietuvos kaimas? Pasirinkite artimiausią miestą.",
      free: "„{c}“ sąraše nėra. Kaina sutartinė", sending: "Siunčiama…", fail: "Išsiųsti nepavyko. Bandykite dar kartą arba susisiekite kitu būdu.",
      bad: "Išsiųsti nepavyko. Patikrinkite laukus ir bandykite dar kartą.", v: "Vilnius"
    },
    en: {
      start: "Choose a town to see the price including travel.", inc: "{c}: travel is already included.",
      far: "{c}, about {k} km from Vilnius: {b} € inspection and {a} € travel.", deal: "Price on request",
      other: "“{c}” does not seem to be in Lithuania. The price is by agreement, so leave your number and we will get in touch. A small village in Lithuania? Choose the nearest town.",
      free: "“{c}” is not on the list. Price on request", sending: "Sending…", fail: "Sending failed. Try again or contact us another way.",
      bad: "Sending failed. Check the fields and try again.", v: "Vilnius"
    },
    ru: {
      start: "Выберите город и увидите цену вместе с дорогой.", inc: "{c}: дорога уже включена в цену.",
      far: "{c}, около {k} км от Вильнюса: {b} € проверка и {a} € дорога.", deal: "Цена договорная",
      other: "Похоже, «{c}» находится не в Литве. Цена договорная: оставьте номер, и мы свяжемся. Небольшая деревня в Литве? Выберите ближайший город.",
      free: "«{c}» нет в списке. Цена договорная", sending: "Отправляем…", fail: "Отправить не удалось. Попробуйте ещё раз или свяжитесь другим способом.",
      bad: "Отправить не удалось. Проверьте поля и попробуйте ещё раз.", v: "Вильнюс"
    }
  }[L] || {};
  function say(k, o) { return T[k].replace(/\{(\w)\}/g, function (m, x) { return o[x]; }); }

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
    var l = e.target.closest && e.target.closest("[data-lang]");
    if (l && (w.location.search || w.location.hash)) l.href = l.getAttribute("href").split(/[?#]/)[0] + w.location.search + w.location.hash;
  });

  /* ---------- Meniu ---------- */
  var burger = qs(".burger"), nav = qs("#nav"), top = qs(".top"), logo = qs(".logo");
  function measure() {
    root.style.setProperty("--lh", (w.innerWidth <= 640 ? logo.offsetHeight + 12 : 0) + "px");
    root.style.setProperty("--navtop", Math.max(0, top.getBoundingClientRect().bottom) + "px");
  }
  function menu(open) {
    measure();
    root.classList.toggle("nav-open", open);
    burger.setAttribute("aria-expanded", String(open));
    qs("span", burger).textContent = burger.getAttribute(open ? "data-close" : "data-open");
  }
  measure();
  w.addEventListener("resize", function () {
    measure();
    if (w.innerWidth > 1100 && root.classList.contains("nav-open")) menu(false);
  });
  burger.addEventListener("click", function () { menu(!root.classList.contains("nav-open")); });
  nav.addEventListener("click", function (e) { if (e.target.closest("a")) menu(false); });
  d.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && root.classList.contains("nav-open")) { menu(false); burger.focus(); }
  });

  /* ---------- Lupa ant automobilio ---------- */
  var hero = qs("[data-lens]");
  if (hero) (function () {
    var stage = qs(".stage", hero), xr = qs(".xr", hero), lens = qs(".lens", hero), hint = qs(".hint", hero);
    var small = matchMedia("(max-width:1000px)"), x = 0, y = 0, tx = 0, ty = 0, held = 0, on = false, seen = true, t0 = 0, W, H, R;
    function size() {
      W = stage.clientWidth; H = stage.clientHeight; R = small.matches ? Math.min(W * .19, H * .3, 150) : Math.min(W * .105, 210);
      xr.style.setProperty("--lr", R + "px"); lens.style.setProperty("--lr", R + "px");
      load();
    }
    function put() {
      [xr, lens].forEach(function (el) { el.style.setProperty("--lx", x.toFixed(1) + "px"); el.style.setProperty("--ly", y.toFixed(1) + "px"); });
    }
    function idle(t) {   /* lėtas kelias nuo variklio iki galinio rato */
      var a = t / 3400, m = small.matches;
      tx = W * (m ? .5 + .3 * Math.sin(a) : .66 + .25 * Math.sin(a));
      ty = H * (m ? .5 + .07 * Math.sin(a * 2.1) : .53 + .06 * Math.sin(a * 2.1));
    }
    function step(t) {
      if (!seen) { on = false; return; }
      t0 = t0 || t;
      if (t > held) idle(t - t0);
      var k = t > held ? .045 : .2;
      x += (tx - x) * k; y += (ty - y) * k; put();
      w.requestAnimationFrame(step);
    }
    function run() { if (!on && !still) { on = true; w.requestAnimationFrame(step); } }
    function move(e) {
      var r = stage.getBoundingClientRect(), nx = e.clientX - r.left, ny = e.clientY - r.top;
      if (!small.matches && nx < W * .4) return;
      tx = nx; ty = Math.min(Math.max(ny, 0), H); held = performance.now() + 2500;
      if (still) { x = tx; y = ty; put(); }
      if (hint) hint.hidden = true;
    }
    hero.addEventListener("pointermove", move, { passive: true });
    stage.addEventListener("pointerdown", move, { passive: true });
    var src = "";
    function load() {
      var u = xr.getAttribute(small.matches ? "data-xm" : "data-x"); if (u === src) return; src = u;
      var im = new Image();
      im.onload = function () { if (src !== u) return; xr.style.backgroundImage = "url(" + u + ")"; lens.classList.add("on"); run(); };
      im.src = u;
    }
    function start() { size(); idle(0); x = tx; y = ty; put(); w.addEventListener("resize", size); }
    d.readyState === "complete" ? start() : w.addEventListener("load", start);
    if (w.IntersectionObserver) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; if (seen && lens.classList.contains("on")) run(); }).observe(stage);
  })();

  /* ---------- Peršvietimas: dešimt patikros dalių ---------- */
  var scan = qs("[data-scan]");
  if (scan) (function () {
    var car = qs(".car", scan), sw = qsa("[data-v]", scan), tabs = qsa(".tabs button", scan), spots = qsa(".spot", scan), txt = qsa("[data-t]", scan), busy = 0;
    function wipe(v) {
      car.classList.add("busy"); car.classList.toggle("x-on", v); clearTimeout(busy);
      busy = setTimeout(function () { car.classList.remove("busy"); }, still ? 0 : 2500);
      sw.forEach(function (b) { b.setAttribute("aria-pressed", String((b.getAttribute("data-v") === "1") === v)); });
    }
    function pick(i) {
      tabs.forEach(function (b, n) { b.setAttribute("aria-pressed", String(n === i)); });
      spots.forEach(function (b, n) { b.classList.toggle("on", n === i); });
      txt.forEach(function (b, n) { b.hidden = n !== i; });
    }
    sw.forEach(function (b) { b.addEventListener("click", function () { wipe(b.getAttribute("data-v") === "1"); }); });
    tabs.concat(spots).forEach(function (b) { b.addEventListener("click", function () { pick(+b.getAttribute("data-i")); }); });
    pick(0);
    if (!w.IntersectionObserver) return wipe(true);
    var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); setTimeout(function () { wipe(true); }, 500); } }, { threshold: .5 });
    io.observe(qs(".pic", car));
  })();

  /* ---------- Miestų sąrašas ---------- */
  var P = w.PLACES || [], name = function (p) { return L === "ru" ? p[2] : p[0]; };
  function norm(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[\s\-().,]+/g, " ").trim(); }
  /* „Каунас“, „Kaunas“ ir „kaunas“ turi rasti tą patį miestą */
  function find(v) {
    var k = norm(v); if (!k) return null;
    for (var i = 0; i < P.length; i++) if (norm(P[i][0]) === k || norm(P[i][2]) === k) return P[i];
    return null;
  }
  function match(v) {
    var k = norm(v), a = [], b = [];
    P.forEach(function (p) {
      var x = norm(p[0]), y = norm(p[2]);
      if (!x.indexOf(k) || !y.indexOf(k)) a.push(p); else if (k.length > 1 && (x.indexOf(" " + k) > 0 || y.indexOf(" " + k) > 0)) b.push(p);
    });
    return a.concat(b);
  }
  var BIG = 5;   /* didžiausi miestai rodomi pirmi, kiti pagal abėcėlę */
  var ALL = P.slice(0, BIG).concat(P.slice(BIG).sort(function (a, b) { return name(a).localeCompare(name(b), L); }));
  qsa("[data-combo]").forEach(function (box) {
    var inp = qs("input", box), ul = qs("ul", box), btn = qs("button", box), cur = -1, items = [];
    function close() { ul.hidden = true; inp.setAttribute("aria-expanded", "false"); inp.removeAttribute("aria-activedescendant"); cur = -1; }
    function set(v) { inp.value = v; close(); inp.dispatchEvent(new Event("change", { bubbles: true })); }
    function mark(i) {
      if (!items.length) return;
      cur = (i + items.length) % items.length;
      items.forEach(function (li, n) { li.setAttribute("aria-selected", String(n === cur)); });
      inp.setAttribute("aria-activedescendant", items[cur].id); items[cur].scrollIntoView({ block: "nearest" });
    }
    function open(all) {
      var v = inp.value.trim(), list = all || !v ? ALL : match(v);
      ul.textContent = "";
      items = list.map(function (p) { return row(name(p), p[1] ? p[1] + " km" : "", name(p)); });
      if (!items.length) items = [row(say("free", { c: v }), "", v)];
      if (ul.hidden && w.innerWidth <= 1000) box.scrollIntoView({ block: "start" });   /* kad sąrašo neuždengtų klaviatūra */
      ul.hidden = false; ul.scrollTop = 0; cur = -1; inp.setAttribute("aria-expanded", "true");
    }
    function row(text, side, value) {
      var li = d.createElement("li"); li.id = ul.id + "-" + ul.children.length; li.setAttribute("role", "option"); li.setAttribute("aria-selected", "false");
      li.appendChild(d.createTextNode(text));
      if (side) { var s = d.createElement("span"); s.textContent = side; li.appendChild(s); }
      li.addEventListener("mousedown", function (e) { e.preventDefault(); });
      li.addEventListener("click", function () { set(value); });
      ul.appendChild(li); return li;
    }
    inp.addEventListener("focus", function () { inp.select(); open(true); });
    inp.addEventListener("click", function () { if (ul.hidden) open(true); });
    inp.addEventListener("input", function () { open(false); });
    inp.addEventListener("blur", close);
    btn.addEventListener("mousedown", function (e) { e.preventDefault(); if (ul.hidden) { inp.focus(); open(true); } else close(); });
    inp.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); if (ul.hidden) open(true); mark(e.key === "ArrowDown" ? cur + 1 : cur < 0 ? -1 : cur - 1); }
      else if (e.key === "Enter" && !ul.hidden) { e.preventDefault(); if (cur >= 0) items[cur].click(); else if (inp.value.trim() && !find(inp.value)) items[0].click(); else set(inp.value); }
      else if (e.key === "Escape") close();
    });
  });

  /* ---------- Kainos skaičiuoklė ----------
     Vilnius ir 25 km aplink: bazinė kaina. Toliau +50 € už kiekvieną pradėtą 100 km, į vieną pusę. */
  function extra(km) { return km <= 25 ? 0 : 50 * Math.ceil((km - 25) / 100); }
  qsa("[data-calc]").forEach(function (box) {
    var city = qs("[name=calc-city]", box), out = qs("[data-price]", box), info = qs("[data-info]", box), go = qs("[data-order]", box);
    var other = qs("[data-other]", box), map = qs("[data-map]", box), road = qs("[data-road]", box), sent = "", timer = 0;
    var svcs = qsa("[name=calc-service]", box);
    function svc() { return svcs.filter(function (s) { return s.type !== "radio" || s.checked; })[0]; }
    function render(done) {
      var o = svc(), base = +o.getAttribute("data-base"), v = city.value.trim(), hit = find(v), add = hit ? extra(hit[1]) : 0;
      /* kol rašoma ir dar yra tinkamų miestų, neskubame sakyti, kad vietos nėra */
      var foreign = !!v && !hit && (done || !match(v).length);
      out.textContent = foreign ? T.deal : (base + add) + " €"; out.classList.toggle("txt", foreign);
      other.hidden = !foreign; go.hidden = foreign;
      info.textContent = foreign ? say("other", { c: v }) : !hit ? T.start : say(add ? "far" : "inc", { c: name(hit), k: hit[1], b: base, a: add });
      qs("[name=service]", other).value = o.value; qs("[name=city]", other).value = v;
      if (map) {
        var g0 = null;
        qsa("[data-city]", map).forEach(function (g) { var on = hit && g.getAttribute("data-city") === hit[0]; g.classList.toggle("on", !!on); if (on) g0 = qs("circle", g); });
        road.setAttribute("x2", g0 ? g0.getAttribute("cx") : road.getAttribute("x1")); road.setAttribute("y2", g0 ? g0.getAttribute("cy") : road.getAttribute("y1"));
      }
      clearTimeout(timer);
      if (hit && sent !== o.value + hit[0]) timer = setTimeout(function () {
        sent = o.value + hit[0];
        track("calculate_price", { service: o.value, city: hit[0], value: base + add });
      }, 1200);
      go.href = go.getAttribute("data-href") + "?paslauga=" + encodeURIComponent(o.value) + (hit ? "&miestas=" + encodeURIComponent(hit[0]) : "") + "#uzklausa";
    }
    svcs.forEach(function (s) { s.addEventListener("change", function () { render(true); }); });
    city.addEventListener("input", function () { render(false); });
    city.addEventListener("change", function () { render(true); });
    if (map) map.addEventListener("click", function (e) {
      var g = e.target.closest("[data-city]"); if (!g) return;
      city.value = name(find(g.getAttribute("data-city"))); render(true);
    });
    render(true);
  });

  /* ---------- Formos ---------- */
  var q; try { q = new URLSearchParams(w.location.search); } catch (e) { q = null; }
  qsa("form[data-ajax]").forEach(function (form) {
    var ts = qs("[name=ts]", form); if (ts) ts.value = Math.floor(Date.now() / 1000);
    var lead = qs("[name=form]", form).value === "uzklausa", s = qs("[name=service]", form), c = qs("[name=city]", form);
    if (q && s && s.options) {
      if (q.get("paslauga")) qsa("option", s).forEach(function (o) { if (o.value === q.get("paslauga")) s.value = o.value; });
      if (q.get("miestas")) { var p = find(q.get("miestas")); c.value = p ? name(p) : q.get("miestas").slice(0, 100); }
    }
    var src = qs("[name=source]", form);
    if (src && w.AI && w.AI.source) src.value = w.AI.source();
    function lt(v) { var p = find(v); return p ? p[0] : v; }
    function done() {
      if (!lead) return later("contract_withdrawal", {});
      var price = { "Vieno automobilio patikra": 150, "Trijų automobilių patikra": 300, "Automobilio parinkimas": 500 };
      later("generate_lead", { service: s.value, city: lt(c.value).slice(0, 60) || undefined, value: price[s.value] || 150 });
    }
    var status = qs("[role=status]", form), btn = qs("[type=submit]", form);
    function tell(t) { status.textContent = t; status.hidden = false; }
    if (q && q.get("klaida")) tell(T.bad);
    if (lead) form.addEventListener("input", function first() { form.removeEventListener("input", first); track("lead_form_start", {}); });
    form.addEventListener("submit", function (e) {
      if (!w.fetch) return;
      e.preventDefault();
      var label = btn.innerHTML, data = new FormData(form);
      if (lead) data.set("city", lt(c.value));
      btn.disabled = true; btn.textContent = T.sending; status.hidden = true;
      fetch(form.action, { method: "POST", body: data, headers: { Accept: "application/json" } })
        .then(function (r) { return r.json(); })
        .then(function (r) {
          if (r.ok) { done(); w.location.href = form.getAttribute("data-next"); return; }
          throw new Error(r.error || "");
        })
        .catch(function (err) {
          btn.disabled = false; btn.innerHTML = label;
          if (lead) track("lead_form_error", {});
          tell(err && err.message && !/JSON|fetch|network|token|load failed/i.test(err.message) ? err.message : T.fail);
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
