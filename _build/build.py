#!/usr/bin/env python3
"""Sugeneruoja autoinspect.lt puslapius į site/. Paleidimas: python3 _build/build.py

Įmonės duomenys: company.json, miestai ir atstumai: places.json, teisiniai tekstai: legal/*.html,
puslapių turinys: pages.py. CSS, JS, nuotraukos ir send.php laikomi tiesiai site/ aplanke.
"""
import hashlib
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


def asset(path):
    """Failo adresas su turinio žyma, kad naršyklė pasiimtų naują versiją."""
    return f"/{path}?v={hashlib.sha256((SITE / path).read_bytes()).hexdigest()[:8]}"


def photo(name, alt, sizes, cls="", eager=False):
    """<img> su visais site/img/foto/<name>-<plotis>.webp dydžiais."""
    from PIL import Image
    files = sorted(((int(p.stem.rsplit("-", 1)[1]), p) for p in (SITE / "img/foto").glob(f"{name}-*.webp")
                    if p.stem.rsplit("-", 1)[0] == name))
    if not files:
        raise SystemExit(f"Nėra nuotraukos {name}")
    width, height = Image.open(files[-1][1]).size
    srcset = ", ".join(f"/img/foto/{p.name} {w}w" for w, p in files)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="/img/foto/{files[-1][1].name}" srcset="{srcset}" sizes="{sizes}" width="{width}" '
            f'height="{height}" alt="{escape(alt)}" {load}{f" class={cls}" if cls else ""}>')


def travel(km):
    """Vilnius ir 25 km aplink įskaičiuota, toliau 50 € už kiekvieną pradėtą 100 km į vieną pusę."""
    return 0 if km <= 25 else 50 * math.ceil((km - 25) / 100)


NAV = [("/paslaugos/", "Paslaugos"), ("/kainos/", "Kainos"),
       ("/patikrinti-automobiliai/", "Patikrinti automobiliai"), ("/kontaktai/", "Kontaktai")]


def business():
    return {
        "@type": "AutomotiveBusiness", "@id": URL + "/#imone", "name": C["brand"], "legalName": C["legal_name"],
        "url": URL + "/", "logo": URL + "/img/logo.png", "image": URL + "/img/og.jpg",
        "telephone": C["phone"].replace(" ", ""), "email": C["email"], "vatID": C["vat_code"], "taxID": C["code"],
        "address": {"@type": "PostalAddress", "streetAddress": "Krivių g. 5", "postalCode": "LT-01204",
                    "addressLocality": "Vilnius", "addressCountry": "LT"},
        "areaServed": {"@type": "Country", "name": "Lietuva"}, "priceRange": "150–500 €",
        "sameAs": [C["facebook"], C["instagram"]],
    }


def layout(p):
    path, title, desc = p["path"], p["title"], p["desc"]
    index = p.get("index", True)
    graph = [business(), {"@type": "WebSite", "@id": URL + "/#svetaine", "url": URL + "/", "name": C["brand"],
                          "inLanguage": "lt", "publisher": {"@id": URL + "/#imone"}}] + p.get("ld", [])
    crumbs = p.get("crumbs", [])
    if crumbs:
        trail = [("Pradžia", "/")] + crumbs
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": URL + u} for i, (n, u) in enumerate(trail)]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    nav = "".join(f'<a href="{u}"{" aria-current=page" if path == u else ""}>{t}</a>' for u, t in NAV)
    crumb_html = ""
    if crumbs:
        links = ['<a href="/">Pradžia</a>'] + [f'<a href="{u}">{n}</a>' for n, u in crumbs[:-1]] + [f"<span>{crumbs[-1][0]}</span>"]
        crumb_html = f'<nav class="crumb wrap" aria-label="Kelias">{" / ".join(links)}</nav>'
    head = f"""<!doctype html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{f'<link rel="canonical" href="{URL}{path}">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website">
<meta property="og:locale" content="lt_LT">
<meta property="og:site_name" content="{C['brand']}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/img/favicon.png">
<link rel="preload" href="/fonts/onest-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/onest-latin-ext.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('css/style.css')}">
<script src="{asset('js/consent.js')}" data-gtm="{C['gtm']}" data-policy="/slapuku-politika/"></script>
<script type="application/ld+json">{ld}</script>
</head>"""
    return f"""{head}
<body>
<a class="skip" href="#turinys">Pereiti prie turinio</a>
<header class="top"><div class="wrap">
<a class="logo" href="/" aria-label="Autoinspect, pradžia"><img src="/img/logo.webp" width="480" height="281" alt="Autoinspect.lt"></a>
<nav id="nav" aria-label="Pagrindinis meniu">{nav}</nav>
<a class="tel" href="{TEL}">{C['phone']}</a>
<a class="btn" href="/kontaktai/#uzklausa">Užsakyti patikrą</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav">Meniu</button>
</div></header>
<main id="turinys">
{crumb_html}
{p['body']}
</main>
<footer class="foot"><div class="wrap">
<div class="g">
<div><img src="/img/logo-white.webp" width="480" height="281" alt="Autoinspect.lt" loading="lazy">
<p><a class="big" href="{TEL}">{C['phone']}</a><br><a href="{MAIL}">{C['email']}</a></p></div>
<div><h2>Paslaugos</h2><ul>
<li><a href="/paslaugos/vieno-automobilio-patikra/">Vieno automobilio patikra</a></li>
<li><a href="/paslaugos/triju-automobiliu-patikra/">Trijų automobilių patikra</a></li>
<li><a href="/paslaugos/automobilio-parinkimas/">Automobilio parinkimas</a></li>
<li><a href="/paslaugos/patikra-uzsienyje/">Patikra užsienyje</a></li>
<li><a href="/kaip-patikrinti-automobili/">Kaip patikrinti automobilį pačiam</a></li></ul></div>
<div><h2>Sąlygos</h2><ul>
<li><a href="/paslaugu-teikimo-salygos/">Paslaugų teikimo sąlygos</a></li>
<li><a href="/grazinimo-politika/">Pinigų grąžinimas</a></li>
<li><a href="/privatumo-politika/">Privatumo politika</a></li>
<li><a href="/slapuku-politika/">Slapukų politika</a></li>
<li><button type="button" data-cookies>Slapukų nustatymai</button></li>
<li><a href="/atsisakyti-sutarties/">Atsisakyti sutarties čia</a></li></ul></div>
<div><h2>{C['legal_name']}</h2><ul class="req">
<li>Įmonės kodas {C['code']}</li><li>PVM kodas {C['vat_code']}</li><li>{C['address']}</li>
<li><a href="{C['facebook']}" rel="noopener" target="_blank">Facebook</a></li>
<li><a href="{C['instagram']}" rel="noopener" target="_blank">Instagram</a></li></ul></div>
</div>
<p class="end">© 2026 {C['legal_name']}. Kainos nurodytos su PVM.</p>
</div></footer>
{'' if p.get('nobar') else f'<div class="bar"><a href="{TEL}">Skambinti</a><a class="r" href="/kontaktai/#uzklausa">Užsakyti patikrą</a></div>'}
<script src="{asset('js/main.js')}" defer></script>
</body>
</html>
"""


def fill(text):
    """{{raktas}} pakeičia įmonės duomenimis; nežinomas raktas sustabdo surinkimą."""
    extra = {"tel": TEL, "mail": MAIL}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: {**C, **extra}[m[1]], text)


def main():
    from pages import PAGES
    urls = []
    for p in PAGES:
        p["body"] = fill(p["body"])
        out = SITE / (p.get("file") or p["path"].strip("/") + "/index.html").lstrip("/")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(layout(p))
        if p.get("index", True):
            urls.append(p["path"])
        words = len(re.sub(r"<[^>]+>", " ", unescape(p["body"])).split())
        print(f"{p['path']:<48}{len(p['title']):>4}{len(p['desc']):>5}{words:>6}")
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{URL}{u}</loc><lastmod>{C['updated_iso']}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    (SITE / "robots.txt").write_text(f"User-agent: *\nDisallow: /send.php\n\nSitemap: {URL}/sitemap.xml\n")


if __name__ == "__main__":
    import sys
    sys.modules["build"] = sys.modules["__main__"]  # pages.py importuoja iš build
    main()
