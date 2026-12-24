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

  var box = null, opener = null;
  function close() { if (box) { box.remove(); box = null; if (opener) { opener.focus(); opener = null; } } }
  function open(full) {
    if (box) { box.remove(); }
    box = d.createElement("section");
    box.className = "ck"; box.setAttribute("aria-label", "Slapukų pasirinkimas"); box.tabIndex = -1;
    box.innerHTML =
      '<p class="ck-t">Ar galime naudoti slapukus?</p>' +
      '<p>Statistikos slapukai parodo, kas svetainėje veikia. Rinkodaros slapukai parodo, ar veikia mūsų reklama. Be jūsų sutikimo jų neįrašome. <a href="' + POLICY + '">Slapukų politika</a></p>' +
      '<div class="ck-o"' + (full ? "" : " hidden") + ">" +
      '<label><input type="checkbox" checked disabled><span><b>Būtinieji</b> Įsimena šį pasirinkimą. Visada įjungti.</span></label>' +
      '<label><input type="checkbox" name="a"' + (c && c.a ? " checked" : "") + '><span><b>Statistika</b> „Google Analytics“: lankomi puslapiai ir apsilankymų šaltiniai.</span></label>' +
      '<label><input type="checkbox" name="m"' + (c && c.m ? " checked" : "") + '><span><b>Rinkodara</b> „Google Ads“: reklamos rezultatai ir mūsų reklama jau buvusiems svetainėje.</span></label></div>' +
      '<div class="ck-b"><button type="button" class="btn dark" data-k="none">Atmesti visus</button><button type="button" class="btn dark" data-k="all">Sutikti su visais</button>' +
      '<button type="button" class="btn line" data-k="more">' + (full ? "Išsaugoti pasirinkimą" : "Pasirinkti") + "</button></div>";
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-k]"); if (!b) return;
      var k = b.getAttribute("data-k"), o = box.querySelector(".ck-o");
      if (k === "none") save(0, 0);
      else if (k === "all") save(1, 1);
      else if (o.hidden) { o.hidden = false; b.textContent = "Išsaugoti pasirinkimą"; }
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
