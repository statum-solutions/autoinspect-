#!/usr/bin/env python3
"""Sugeneruoja autoinspect.lt puslapius trimis kalbomis į site/. Paleidimas: python3 _build/build.py

Įmonės duomenys: company.json, miestai ir atstumai: places.json, tekstai: texts/{lt,en,ru}.py,
teisiniai tekstai: legal/<kalba>/*.html, puslapių išdėstymas: pages.py, ikonos: icons/*.svg.
CSS, JS, paveikslai ir send.php laikomi tiesiai site/ aplanke.
"""
import hashlib
import importlib
import json
import math
import re
from html import escape, unescape
from pathlib import Path

HERE = Path(__file__).parent
SITE = HERE.parent / "site"
C = json.loads((HERE / "company.json").read_text())
PLACES = json.loads((HERE / "places.json").read_text())
URL = "https://" + C["domain"]
TEL = "tel:" + C["phone"].replace(" ", "")
MAIL = "mailto:" + C["email"]
LANGS = ("lt", "en", "ru")

# lietuviškas adresas: (angliškas, rusiškas)
PATHS = {
    "/": ("/en/", "/ru/"),
    "/paslaugos/": ("/en/services/", "/ru/uslugi/"),
    "/paslaugos/vieno-automobilio-patikra/": ("/en/services/single-car-inspection/", "/ru/uslugi/proverka-avto/"),
    "/paslaugos/triju-automobiliu-patikra/": ("/en/services/three-car-inspection/", "/ru/uslugi/proverka-treh-avto/"),
    "/paslaugos/automobilio-parinkimas/": ("/en/services/car-sourcing/", "/ru/uslugi/podbor-avto/"),
    "/paslaugos/patikra-uzsienyje/": ("/en/services/inspection-abroad/", "/ru/uslugi/proverka-za-granicej/"),
    "/kainos/": ("/en/prices/", "/ru/ceny/"),
    "/kaip-patikrinti-automobili/": ("/en/how-to-check-a-used-car/", "/ru/kak-proverit-avto/"),
    "/kontaktai/": ("/en/contact/", "/ru/kontakty/"),
    "/aciu/": ("/en/aciu/", "/ru/aciu/"),
    "/paslaugu-teikimo-salygos/": ("/en/terms/", "/ru/usloviya/"),
    "/grazinimo-politika/": ("/en/refund-policy/", "/ru/vozvrat-deneg/"),
    "/privatumo-politika/": ("/en/privacy-policy/", "/ru/konfidencialnost/"),
    "/slapuku-politika/": ("/en/cookie-policy/", "/ru/cookie/"),
    "/atsisakyti-sutarties/": ("/en/withdraw/", "/ru/otkaz-ot-dogovora/"),
    "/atsisakyti-sutarties/gauta/": ("/en/withdraw/received/", "/ru/otkaz-ot-dogovora/polucheno/"),
}


def loc(path, lang):
    """Lietuviškas puslapio adresas → tos pačios paskirties adresas kita kalba."""
    if lang == "lt":
        return path
    base, tail = re.match(r"([^?#]*)(.*)", path).groups()
    return PATHS[base][LANGS.index(lang) - 1] + tail


def localize(html, lang):
    """Pakeičia vidines nuorodas; nežinomas adresas sustabdo surinkimą."""
    return re.sub(r'((?:href|data-next|data-href|data-policy)=")(/(?!css|js|img|fonts|pavyzdys|send)[^"]*)"',
                  lambda m: f'{m[1]}{loc(m[2], lang)}"', html)


def asset(path):
    """Failo adresas su turinio žyma, kad naršyklė pasiimtų naują versiją."""
    return f"/{path}?v={hashlib.sha256((SITE / path).read_bytes()).hexdigest()[:8]}"


def sprite():
    """Visos ikonos viename faile. Antras atspalvis valdomas CSS kintamaisiais --i2 ir --io."""
    out = []
    for f in sorted((HERE / "icons").glob("*.svg")):
        body = re.search(r"<svg[^>]*>(.*)</svg>", f.read_text(), re.S)[1]
        body = body.replace('opacity="0.2"', 'style="fill:var(--i2,currentColor);opacity:var(--io,.2)"')
        out.append(f'<symbol id="{f.stem}" viewBox="0 0 256 256">{body}</symbol>')
    (SITE / "img/icons.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" fill="currentColor">' + "".join(out) + "</svg>")


def icon(name, cls="i"):
    if not (HERE / f"icons/{name}.svg").exists():
        raise SystemExit(f"Nėra ikonos {name}")
    return f'<svg class="{cls}" aria-hidden="true"><use href="{asset("img/icons.svg")}#{name}"/></svg>'


def travel(km):
    """Vilnius ir 25 km aplink įskaičiuota, toliau 50 € už kiekvieną pradėtą 100 km į vieną pusę."""
    return 0 if km <= 25 else 50 * math.ceil((km - 25) / 100)


def business(t):
    return {
        "@type": "AutomotiveBusiness", "@id": URL + "/#imone", "name": C["brand"], "legalName": C["legal_name"],
        "url": URL + "/", "logo": URL + "/img/logo.png", "image": URL + "/img/og.jpg",
        "telephone": C["phone"].replace(" ", ""), "email": C["email"], "vatID": C["vat_code"], "taxID": C["code"],
        "address": {"@type": "PostalAddress", "streetAddress": "Krivių g. 5", "postalCode": "LT-01204",
                    "addressLocality": "Vilnius", "addressCountry": "LT"},
        "areaServed": {"@type": "Country", "name": t.UI["country"]}, "priceRange": "150–500 €",
        "availableLanguage": ["lt", "en", "ru"], "sameAs": [C["facebook"], C["instagram"]],
    }


def layout(p, t, lang):
    from pages import SERVICE_LIST
    u, path, title, desc = t.UI, p["path"], p["title"], p["desc"]
    index = p.get("index", True)
    here = lambda l: loc(path, l) if path in PATHS else loc("/", l)
    graph = [business(t), {"@type": "WebSite", "@id": URL + "/#svetaine", "url": URL + "/", "name": C["brand"],
                           "inLanguage": list(LANGS), "publisher": {"@id": URL + "/#imone"}}] + p.get("ld", [])
    crumbs, crumb_html = p.get("crumbs", []), ""
    if crumbs:
        trail = [(u["home"], "/")] + crumbs
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": URL + loc(a, lang)} for i, (n, a) in enumerate(trail)]})
        links = [f'<a href="{a}">{n}</a>' for n, a in trail[:-1]] + [f"<span>{crumbs[-1][0]}</span>"]
        crumb_html = f'<nav class="crumb" aria-label="{u["crumbs"]}">{"<i>/</i>".join(links)}</nav>'
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{URL}{here(l)}">\n' for l in LANGS) \
        + f'<link rel="alternate" hreflang="x-default" href="{URL}{here("lt")}">'
    # viengubos kabutės: localize() šių nuorodų neliečia, jos jau veda į reikiamą kalbą
    langs = "".join(f'<a href=\'{here(l)}\' lang="{l}" hreflang="{l}" title="{importlib.import_module("texts." + l).UI["name"]}"'
                    f'{" aria-current=true" if l == lang else ""} data-lang>{l.upper()}</a>' for l in LANGS)
    langs = f'<div class="langs" role="group" aria-label="{u["lang"]}">{langs}</div>'
    cur = lambda a: ' aria-current="page"' if a == path else ""
    subs = "".join(f'<a href="{a}"{cur(a)}>{icon(ic)}<span>{t.SERVICES[k][0]}</span><b>{t.SERVICES[k][1]}</b></a>' for k, a, _, _, ic in SERVICE_LIST)
    nav = (f'<div class="has"><a href="/paslaugos/"{cur("/paslaugos/")}>{u["services"]}{icon("caret-down")}</a><div class="sub">{subs}</div></div>'
           + "".join(f'<a href="{a}"{cur(a)}>{u[k]}</a>' for a, k in
                     (("/kainos/", "prices"), ("/kaip-patikrinti-automobili/", "guide"), ("/kontaktai/", "contact"))))
    order = "#uzklausa" if path in ("/", "/kontaktai/") else "/kontaktai/#uzklausa"
    hero = p.get("hero", "")
    html = f"""<!doctype html>
<html lang="{lang}" translate="no">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="google" content="notranslate">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{f'<link rel="canonical" href="{URL}{here(lang)}">{chr(10)}{alt}' if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website">
<meta property="og:locale" content="{u['locale']}">
<meta property="og:site_name" content="{C['brand']}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{URL}{here(lang)}">
<meta property="og:image" content="{URL}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a0a0b">
<link rel="icon" href="/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/img/favicon.png">
{"".join(f'<link rel="preload" href="/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>{chr(10)}' for f in (("wide-cyrillic", "onest-cyrillic") if lang == "ru" else ("wide-latin", "onest-latin")))}{p.get('preload', '')}<link rel="stylesheet" href="{asset('css/style.css')}">
<script src="{asset('js/consent.js')}" data-gtm="{C['gtm']}" data-policy="/slapuku-politika/"></script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#turinys">{u['skip']}</a>
<header class="top"><div class="wrap">
<a class="logo" href="/" aria-label="Autoinspect.lt"><img src="{asset('img/logo-white.svg')}" width="1618" height="142" alt="Autoinspect.lt"></a>
<nav id="nav" aria-label="{u['main_nav']}">{nav}
<div class="navfoot"><a class="btn" href="{order}">{u['order']}</a><a class="btn line" href="{TEL}">{icon('phone')}{C['phone']}</a>
<p><a href="{C['instagram']}" rel="noopener" target="_blank">{icon('instagram-logo')}Instagram</a><a href="{C['facebook']}" rel="noopener" target="_blank">{icon('facebook-logo')}Facebook</a></p></div></nav>
{langs}
<a class="tel" href="{TEL}" aria-label="{u['call']} {C['phone']}">{icon('phone-call')}<span>{C['phone']}</span></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" data-open="{u['menu']}" data-close="{u['close']}"><i></i><span>{u['menu']}</span></button>
</div></header>
<main id="turinys">
{hero.replace('<!--crumb-->', crumb_html)}
{p['body']}
</main>
<footer class="foot"><div class="wrap">
<img class="flogo" src="{asset('img/logo-white.svg')}" width="1618" height="142" alt="Autoinspect.lt" loading="lazy">
<div class="g">
<div><p><a class="big" href="{TEL}">{C['phone']}</a><br><a href="{MAIL}">{C['email']}</a></p>
<p class="soc"><a href="{C['instagram']}" rel="noopener" target="_blank">{icon('instagram-logo')}Instagram</a><a href="{C['facebook']}" rel="noopener" target="_blank">{icon('facebook-logo')}Facebook</a></p></div>
<div><h2>{u['services']}</h2><ul>
{"".join(f'<li><a href="{a}">{t.SERVICES[k][0]}</a></li>' for k, a, _, _, _ in SERVICE_LIST)}
<li><a href="/kaip-patikrinti-automobili/">{t.GUIDE['crumb']}</a></li></ul></div>
<div><h2>{u['terms_h']}</h2><ul>
<li><a href="/paslaugu-teikimo-salygos/">{u['terms']}</a></li>
<li><a href="/grazinimo-politika/">{u['refund']}</a></li>
<li><a href="/privatumo-politika/">{u['privacy']}</a></li>
<li><a href="/slapuku-politika/">{u['cookies']}</a></li>
<li><button type="button" data-cookies>{u['cookie_set']}</button></li>
<li><a href="/atsisakyti-sutarties/">{u['withdraw']}</a></li></ul></div>
<div><h2>{C['legal_name']}</h2><ul class="req">
<li>{u['code']} {C['code']}</li><li>{u['vat']} {C['vat_code']}</li><li>{C['address']}</li></ul></div>
</div>
<p class="end"><span>© 2026 {C['legal_name']}. {u['vat_note']} {u['info']}</span><span>{u['model']}: <a href="https://github.com/vevalabs/openx-assets" rel="noopener">OpenX Assets</a> (mk2design, razor24, myedsu, Ajay Gawde, Armored Wave), <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener license">CC BY 4.0</a>, {u['changed']}. {u['marks']}</span></p>
</div></footer>
{'' if p.get('nobar') else f'<div class="bar"><a href="{TEL}">{icon("phone-call")}{u["call"]}</a><a class="r" href="{order}">{u["order"]}</a></div>'}
{f'<script src="{asset("js/places.js")}" defer></script>{chr(10)}' if "data-combo" in p["body"] else ""}<script src="{asset('js/main.js')}" defer></script>
</body>
</html>
"""
    return localize(fill(html), lang)


def fill(text):
    """{{raktas}} pakeičia įmonės duomenimis; nežinomas raktas sustabdo surinkimą."""
    extra = {"tel": TEL, "mail": MAIL}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: {**C, **extra}[m[1]], text)


def main():
    from pages import pages
    sprite()
    urls = []
    for lang in LANGS:
        t = importlib.import_module("texts." + lang)
        for p in pages(t, lang):
            if p.get("file") and lang != "lt":
                continue
            out = SITE / (p.get("file") or loc(p["path"], lang).strip("/") + "/index.html").lstrip("/")
            out.parent.mkdir(parents=True, exist_ok=True)
            html = layout(p, t, lang)
            out.write_text(html)
            if p.get("index", True):
                urls.append((p["path"], lang))
            words = len(re.sub(r"<[^>]+>", " ", unescape(p["body"])).split())
            print(f"{lang} {loc(p['path'], lang) if p['path'] in PATHS else p['path']:<46}{len(p['title']):>4}{len(p['desc']):>5}{words:>6}")
    alt = lambda path: "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{URL}{loc(path, l)}"/>' for l in LANGS)
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "".join(f"<url><loc>{URL}{loc(u, l)}</loc><lastmod>{C['updated_iso']}</lastmod>{alt(u)}</url>\n" for u, l in urls) + "</urlset>\n")
    (SITE / "robots.txt").write_text(f"User-agent: *\nDisallow: /send.php\n\nSitemap: {URL}/sitemap.xml\n")


if __name__ == "__main__":
    import sys
    sys.modules["build"] = sys.modules["__main__"]  # pages.py importuoja iš build
    main()
