/* Slapukų sutikimas. Kol lankytojas nesutinka su statistika, „Google Tag Manager“ visai
   neįkeliamas: jokių užklausų „Google“ nesiunčiama. Sutikus perduodama tiksli būsena (Consent Mode v2). */
(function () {
  "use strict";
  var w = window, d = document, KEY = "ai_consent", ATTR = "ai_source", YEAR = 31536e6, V = 1;
  var tag = d.currentScript, GTM = tag.getAttribute("data-gtm"), POLICY = tag.getAttribute("data-policy");
  w.dataLayer = w.dataLayer || [];
  function gtag() { w.dataLayer.push(arguments); }
  function get(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function set(k, v) { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function state(c) {
    var a = c && c.a ? "granted" : "denied", m = c && c.m ? "granted" : "denied";
    return { analytics_storage: a, ad_storage: m, ad_user_data: m, ad_personalization: m };
  }
  var c = get(KEY);
  if (!c || c.v !== V || !c.t || Date.now() - c.t > YEAR) c = null;
  gtag("consent", "default", state(c));
  gtag("set", "ads_data_redaction", !(c && c.m));

  var loaded = false;
  function load() {
    if (loaded || !GTM) return;
    loaded = true;
    w.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
    var s = d.createElement("script"); s.async = true;
    s.src = "https://www.googletagmanager.com/gtm.js?id=" + GTM;
    d.head.appendChild(s);
  }

  /* Iš kur atėjo lankytojas. Saugoma tik sutikus su statistika. */
  var KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "gbraid", "wbraid", "fbclid"];
  function here() {
    var out = [], q; try { q = new URLSearchParams(w.location.search); } catch (e) { return ""; }
    KEYS.forEach(function (k) { if (q.get(k)) out.push(k + "=" + q.get(k).slice(0, 120)); });
    try { var h = d.referrer && new URL(d.referrer).hostname; if (h && h !== w.location.hostname) out.push("iš " + h); } catch (e) {}
    return out.join("; ").slice(0, 500);
  }
  function remember() { var h = here(); if (h) set(ATTR, { s: h, t: Date.now() }); }
  w.AI = {
    /* Įvykis statistikai. Be sutikimo nieko nerenka. */
    event: function (name, data) { if (c && c.a) w.dataLayer.push(Object.assign({ event: name, service: undefined, city: undefined, value: undefined }, data)); },
    stats: function () { return !!(c && c.a); },
    source: function () {
    if (!c || !c.a) return "";
    var s = get(ATTR); return s && Date.now() - s.t < 90 * 864e5 ? s.s : "";
    }
  };
  function clean(re) {
    var h = w.location.hostname.replace(/^www\./, "");
    d.cookie.split(";").forEach(function (x) {
      var n = x.split("=")[0].trim(); if (!re.test(n)) return;
      ["", "; domain=" + h, "; domain=." + h].forEach(function (dm) { d.cookie = n + "=; Max-Age=0; path=/" + dm; });
    });
  }
  if (c && c.a) { remember(); load(); }

  function save(a, m) {
    var before = c;
    c = { a: a ? 1 : 0, m: m ? 1 : 0, t: Date.now(), v: V };
    set(KEY, c);
    gtag("consent", "update", state(c)); gtag("set", "ads_data_redaction", !c.m);
    if (c.a) remember(); else { set(ATTR, null); try { sessionStorage.removeItem("ai_event"); } catch (e) {} clean(/^_ga/); }
    if (!c.m) clean(/^_gcl/);
    close();
    /* sutikimas atšauktas: perkrauname, kad jau įkelti scenarijai nustotų veikti */
    if (loaded && before && ((before.a && !c.a) || (before.m && !c.m))) { w.location.reload(); return; }
    if (c.a) load();
  }

  var T = {
    lt: ["Slapukų pasirinkimas", "Ar galime naudoti slapukus?", "Statistikos slapukai parodo, kas svetainėje veikia. Rinkodaros slapukai parodo, ar veikia mūsų reklama. Be jūsų sutikimo jų neįrašome.", "Slapukų politika",
      "Būtinieji", "Įsimena šį pasirinkimą. Visada įjungti.", "Statistika", "„Google Analytics“: lankomi puslapiai ir apsilankymų šaltiniai.", "Rinkodara", "„Google Ads“: reklamos rezultatai ir mūsų reklama jau buvusiems svetainėje.",
      "Atmesti visus", "Sutikti su visais", "Išsaugoti pasirinkimą", "Pasirinkti"],
    en: ["Cookie choice", "May we use cookies?", "Statistics cookies show what works on this website. Marketing cookies show whether our adverts work. We do not set them without your consent.", "Cookie policy",
      "Necessary", "Remember this choice. Always on.", "Statistics", "Google Analytics: pages visited and where visits come from.", "Marketing", "Google Ads: advert results and our adverts for people who have visited the website.",
      "Reject all", "Accept all", "Save my choice", "Choose"],
    ru: ["Выбор cookie", "Можно использовать cookie?", "Cookie статистики показывают, что на сайте работает. Cookie маркетинга показывают, работает ли наша реклама. Без вашего согласия мы их не записываем.", "Политика cookie",
      "Необходимые", "Запоминают этот выбор. Всегда включены.", "Статистика", "Google Analytics: просмотренные страницы и источники визитов.", "Маркетинг", "Google Ads: результаты рекламы и наша реклама для тех, кто уже был на сайте.",
      "Отклонить все", "Принять все", "Сохранить выбор", "Выбрать"]
  }[d.documentElement.lang] || [];
  var box = null, opener = null;
  function close() { if (box) { box.remove(); box = null; if (opener) { opener.focus(); opener = null; } } }
  function open(full) {
    if (box) { box.remove(); }
    box = d.createElement("section");
    box.className = "ck"; box.setAttribute("aria-label", T[0]); box.tabIndex = -1;
    var row = function (attr, on, i) { return '<label><input type="checkbox" ' + attr + (on ? " checked" : "") + "><span><b>" + T[i] + "</b> " + T[i + 1] + "</span></label>"; };
    var btn = function (cls, k, t) { return '<button type="button" class="btn ' + cls + '" data-k="' + k + '">' + t + "</button>"; };
    box.innerHTML =
      '<p class="ck-t">' + T[1] + "</p><p>" + T[2] + ' <a href="' + POLICY + '">' + T[3] + "</a></p>" +
      '<div class="ck-o"' + (full ? "" : " hidden") + ">" + row("disabled", true, 4) + row('name="a"', c && c.a, 6) + row('name="m"', c && c.m, 8) + "</div>" +
      '<div class="ck-b">' + btn("dark", "none", T[10]) + btn("dark", "all", T[11]) + btn("line", "more", full ? T[12] : T[13]) + "</div>";
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-k]"); if (!b) return;
      var k = b.getAttribute("data-k"), o = box.querySelector(".ck-o");
      if (k === "none") save(0, 0);
      else if (k === "all") save(1, 1);
      else if (o.hidden) { o.hidden = false; b.textContent = T[12]; }
      else save(box.querySelector("[name=a]").checked, box.querySelector("[name=m]").checked);
    });
    d.body.appendChild(box);
    if (full) box.focus();
  }
  function ready() {
    if (!c) open(false);
    d.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("[data-cookies]");
      if (b) { opener = b; open(true); }
    });
  }
  d.readyState === "loading" ? d.addEventListener("DOMContentLoaded", ready) : ready();
})();
