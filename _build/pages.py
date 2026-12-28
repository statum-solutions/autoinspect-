"""Puslapių išdėstymas. Tekstai: texts/<kalba>.py. Nuorodos rašomos lietuviškais adresais."""
import json
from html import escape
from pathlib import Path

from build import C, HERE, MAIL, PLACES, SITE, TEL, URL, asset, icon, loc, travel

MAP = json.loads((HERE / "map.json").read_text())
CITY_RU = json.loads((HERE / "places_ru.json").read_text())
KM = dict(PLACES)
# raktas, adresas, lietuviškas pavadinimas (keliauja į laiškus ir statistiką visomis kalbomis), bazė skaičiuoklei, ikona
SERVICE_LIST = [
    ("one", "/paslaugos/vieno-automobilio-patikra/", "Vieno automobilio patikra", 150, "car-profile"),
    ("three", "/paslaugos/triju-automobiliu-patikra/", "Trijų automobilių patikra", 300, "garage"),
    ("pick", "/paslaugos/automobilio-parinkimas/", "Automobilio parinkimas", None, "list-magnifying-glass"),
    ("abroad", "/paslaugos/patikra-uzsienyje/", "Patikra užsienyje", None, "globe-hemisphere-west"),
]
CHECK_ICONS = ["paint-roller", "engine", "gear-six", "tire", "lightning", "cpu", "barcode", "seat", "steering-wheel", "handshake"]
# taškai ant automobilio šono, % paveikslo pločio ir aukščio
SPOTS = [(64, 47), (18, 42), (31, 61), (77.5, 69), (7.5, 46), (33, 43), (35, 27), (49, 45), (20.5, 69), (62, 20)]
CARS = 6                                                              # automobiliai rate, tvarka kaip ring.py
TOWNS = ["Vilnius", "Kaunas", "Klaipėda", "Šiauliai", "Panevėžys", "Alytus", "Marijampolė", "Mažeikiai", "Jonava", "Utena", "Kėdainiai", "Telšiai",
         "Tauragė", "Ukmergė", "Plungė", "Palanga", "Visaginas", "Kretinga", "Radviliškis", "Druskininkai", "Trakai", "Elektrėnai", "Rokiškis",
         "Biržai", "Šilutė", "Jurbarkas"]
LEFT = {"Visaginas", "Rokiškis", "Utena", "Vilnius"}                    # užrašas kairėje, kad tilptų žemėlapyje
SMALL = {"Raseiniai", "Ukmergė", "Šilutė", "Biržai", "Rokiškis", "Druskininkai", "Telšiai"}
PRICE_RANGE = [150 + travel(101), 150 + travel(136), 150 + travel(308)]
assert PRICE_RANGE == [200, 250, 300]


def places_js():
    """Miestų sąrašas naršyklei: [lietuviškai, km, rusiškai]."""
    data = [[n, km, CITY_RU[n]] for n, km in PLACES]
    (SITE / "js/places.js").write_text("window.PLACES=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")


def picture(name, alt, sizes, eager=False, cls="", lazy_src=False):
    """<img> su visais site/img/auto/<name>-<plotis>.webp dydžiais."""
    from PIL import Image
    files = sorted((int(p.stem.rsplit("-", 1)[1]), p) for p in (SITE / "img/auto").glob(f"{name}-*.webp") if p.stem.rsplit("-", 1)[0] == name)
    if not files:
        raise SystemExit(f"Nėra paveikslo {name}")
    w, h = Image.open(files[-1][1]).size
    ss = ", ".join(f"{asset('img/auto/' + p.name)} {n}w" for n, p in files)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="{asset("img/auto/" + files[-1][1].name)}" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{escape(alt)}" {load}{f" class={cls}" if cls else ""}>')


def ring():
    """Pradžios ratas: šešių automobilių kadrai (w platus, m telefono), jų peršvietimai (wx, mx) ir posūkių filmas."""
    r = {k: [[asset(f"img/ring/{k}{i}-{n}.webp") for n in ns] for i in range(CARS)] for k, ns in (("w", (1600, 2400)), ("m", (750, 1100)))}
    r.update({k + "x": [asset(f"img/ring/{k}x{i}.webp") for i in range(CARS)] for k in "wm"})
    r.update({k + "v": asset(f"img/ring/{k}.mp4") for k in "wm"})
    return r


def tag(text, cls=""):
    return f'<b class="tag {cls}">{text}</b>'


def rows(items):
    return '<dl class="rows">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"


def faq(items):
    html = '<div class="faq">' + "".join(f"<details><summary>{q}{icon('plus')}</summary><p>{a}</p></details>" for q, a in items) + "</div>"
    return html, {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def pages(t, lang):
    if lang == "lt":
        places_js()
    u, F, CA, H = t.UI, t.FORM, t.CALC, t.HOME
    city = (lambda n: CITY_RU[n]) if lang == "ru" else (lambda n: n)
    order = lambda key: "/kontaktai/?paslauga=" + next(s[2] for s in SERVICE_LIST if s[0] == key).replace(" ", "%20") + "#uzklausa"

    def combo(id_, name, label):
        return f"""<div class="fld combo" data-combo><label for="{id_}">{label}</label>
<div class="cb">{icon("map-pin")}<input id="{id_}" name="{name}" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="{id_}-l" autocomplete="off" maxlength="100" placeholder="{CA['ph']}">
<button type="button" tabindex="-1" aria-label="{CA['open']}">{icon("caret-down")}</button></div><ul id="{id_}-l" role="listbox" aria-label="{label}" hidden></ul></div>"""

    def options():
        return "".join(f'<option value="{s[2]}">{t.SERVICES[s[0]][0]}</option>' for s in SERVICE_LIST) + f'<option value="Dar nežinau">{F["unknown"]}</option>'

    def form(id_="uzklausa", short=False):
        hidden = f"""<input type="hidden" name="form" value="uzklausa"><input type="hidden" name="lang" value="{lang}"><input type="hidden" name="ts"><input type="hidden" name="source">
<div class="hp" aria-hidden="true"><label>{F['hp']}<input name="website" tabindex="-1" autocomplete="off"></label></div>"""
        phone = f'<label class="fld">{F["phone"]}<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="40" placeholder="+370"></label>'
        name = f'<label class="fld">{F["name"]}<input name="name" autocomplete="name" maxlength="100"></label>'
        link = f'<label class="fld w">{F["link"]}<input name="link" inputmode="url" autocomplete="off" maxlength="1000" placeholder="{F["link_ph"]}"></label>'
        end = f"""<p role="status" class="w err" hidden></p>
<div class="w"><button class="btn" type="submit">{F['send']}{icon('arrow-right')}</button></div><p class="note w">{F['note']}</p>"""
        if short:
            return f"""<form class="form" id="{id_}" action="/send.php" method="post" data-ajax data-next="/aciu/">{hidden}
<input type="hidden" name="service"><input type="hidden" name="city">{phone}{name}{link}{end}</form>"""
        return f"""<form class="form" id="{id_}" action="/send.php" method="post" data-ajax data-next="/aciu/">{hidden}{phone}{name}
<label class="fld w">{F['service']}<select name="service">{options()}</select></label>{link}
{combo(id_ + "-m", "city", F["city"])}
<label class="fld">{F['email']}<input name="email" type="email" autocomplete="email" maxlength="150"></label>
<label class="fld w">{F['msg']}<textarea name="message" maxlength="4000" rows="3"></textarea></label>{end}</form>"""

    def lt_map():
        dots = ""
        vx, vy = MAP["miestai"]["Vilnius"]
        for n, (x, y) in MAP["miestai"].items():
            left = n in LEFT
            dots += (f'<g data-city="{n}" class="{"s" if n in SMALL else ""}{" v" if n == "Vilnius" else ""}"><circle class="h" cx="{x}" cy="{y}" r="17"/><circle cx="{x}" cy="{y}" r="4"/>'
                     f'<text x="{x - 9 if left else x + 9}" y="{y + 4}"{" text-anchor=end" if left else ""}>{city(n)}</text></g>')
        return (f'<svg class="map" viewBox="-4 0 458 348" data-map aria-hidden="true"><path class="lt" d="{MAP["kelias"]}"/>'
                f'<line data-road x1="{vx}" y1="{vy}" x2="{vx}" y2="{vy}"/>{dots}</svg>')

    def calc(fixed=None, h=None, p=None, big=True):
        s = next((x for x in SERVICE_LIST if x[0] == fixed), None)
        if s:
            svc = f'<input type="hidden" name="calc-service" value="{s[2]}" data-base="{s[3]}">'
        else:
            svc = "".join(f'<label class="opt"><input type="radio" name="calc-service" value="{x[2]}" data-base="{x[3]}"{" checked" if i == 0 else ""}><span>{icon(x[4])}{t.SERVICES[x[0]][0]}</span></label>'
                          for i, x in enumerate(SERVICE_LIST) if x[3])
            svc = f'<fieldset class="opts"><legend>{CA["service"]}</legend>{svc}</fieldset>'
        three = "" if s and fixed != "three" else f"""<fieldset class="opts two3" data-three{"" if s else " hidden"}><legend>{CA["where3"]}</legend>
<label class="opt"><input type="radio" name="calc-where" value="same" checked><span>{CA["same"]}</span></label><label class="opt"><input type="radio" name="calc-where" value="diff"><span>{CA["diff"]}</span></label></fieldset>"""
        more = f'<div data-more data-first="{CA["city1"]}" hidden>{combo("calc-city2", "calc-city2", CA["city2"])}{combo("calc-city3", "calc-city3", CA["city3"])}</div>' if three else ""
        return f"""<section class="calc-s" id="kaina"><div class="wrap calc" data-calc>
<div class="fields"><h2>{h or CA['h']}</h2>{f"<p>{p}</p>" if p else ""}{svc}{three}{combo("calc-city", "calc-city", CA["city"])}{more}
<div class="res" aria-live="polite"><p class="out" data-price>{s[3] if s else 150} €</p><p class="info" data-info>{CA['start']}</p></div>
<a class="btn" data-order data-href="/kontaktai/" href="/kontaktai/#uzklausa">{CA['go']}{icon('arrow-right')}</a>
<div class="other" data-other hidden><h3>{CA['form_h']}</h3>{form("kita-vieta", short=True)}</div></div>
<div class="mapbox">{lt_map()}</div></div></section>"""

    def cards(level="h3"):
        out = ""
        for k, a, _, _, ic in SERVICE_LIST:
            n, price, text = t.SERVICES[k]
            img = {"one": picture("front", "", "(max-width:800px) 100vw, 60vw"), "three": picture("three", "", "(max-width:800px) 100vw, 60vw")}.get(k, "")
            out += (f'<li class="{k}">{img}<a href="{a}">{tag(price)}{icon(ic, "i big")}<{level}>{n}</{level}><p>{text}</p>'
                    f'<span class="go">{u["more"]}{icon("arrow-right")}</span></a></li>')
        return f'<ul class="cards">{out}</ul>'

    def checks():
        return '<ol class="chk">' + "".join(f"<li>{icon(i, 'i big')}<div><h3>{n}</h3><p>{d}</p></div></li>" for i, (n, d) in zip(CHECK_ICONS, t.CHECKS)) + "</ol>"

    def ph(h1, lead="", img=None, extra=""):
        pic = picture(img, "", "100vw", eager=True, cls="bg") if img else ""
        return f'<section class="ph{"" if img else " plain"}">{pic}<div class="wrap"><!--crumb--><h1>{h1}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}{extra}</div></section>'

    # ---------- Pradžia ----------
    faq_html, faq_ld = faq(H["faq"])
    hero = f"""<section class="hero" data-lens>
<div class="stage" data-ring="{escape(json.dumps(ring()))}"><video muted playsinline preload="none" tabindex="-1" aria-hidden="true"></video><picture><source media="(max-width:640px),(max-width:1000px) and (min-height:481px)" srcset="{asset('img/ring/m0-750.webp')} 750w, {asset('img/ring/m0-1100.webp')} 1100w" sizes="100vw">
<img src="{asset('img/ring/w0-1600.webp')}" srcset="{asset('img/ring/w0-1600.webp')} 1600w, {asset('img/ring/w0-2400.webp')} 2400w" sizes="100vw" width="2400" height="1200" alt="{H['ring']}" fetchpriority="high"></picture><img class="nx" alt="" hidden>
<div class="xr" role="img" aria-label="{H['xray']}"></div>
<div class="lens" aria-hidden="true"><i></i></div><div class="grab"></div></div>
<div class="wrap"><div class="txt"><h1>{H['h1']}</h1><p class="lead">{H['lead']}</p>
<div class="acts"><a class="btn" href="#uzklausa">{u['order']}{icon('arrow-right')}</a><a class="btn line" href="#kaina">{u['prices']}</a></div></div></div>
<ul class="facts wrap">{"".join(f"<li>{icon(i, 'i big')}<div><b>{a}</b><span>{b}</span></div></li>" for i, a, b in H['facts'])}</ul></section>"""
    spots = "".join(f'<button type="button" class="spot" style="left:{x}%;top:{y}%" data-i="{i}" tabindex="-1" aria-hidden="true"></button>' for i, (x, y) in enumerate(SPOTS))
    tabs = "".join(f'<li><button type="button" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">{icon(ic, "i big")}<span>{n}</span></button></li>'
                   for i, (ic, (n, _)) in enumerate(zip(CHECK_ICONS, t.CHECKS)))
    texts = "".join(f'<div data-t="{i}"{"" if i == 0 else " hidden"}><h3>{n}</h3><p>{d}</p></div>' for i, (n, d) in enumerate(t.CHECKS))
    pdf = asset(f"pavyzdys/ataskaita-{lang}.pdf")
    home = f"""<section class="scan" data-scan><div class="wrap head"><h2>{H['scan_h']}</h2><p>{H['scan_p']}</p></div>
<div class="wrap"><div class="car"><div class="pic">{picture("side", H["car"], "(max-width:1400px) 100vw, 1320px")}<div class="over">{picture("sidex", H["xray"], "(max-width:1400px) 100vw, 1320px")}</div><i class="beam"></i>{spots}</div></div>
<div class="panel"><ul class="tabs">{tabs}</ul><div class="say" aria-live="polite">{texts}</div></div></div></section>

<section class="s wrap" id="paslaugos"><h2>{H['svc_h']}</h2>{cards()}</section>

{calc(h=H['price_h'], p=H['price_p'])}

<section class="s wrap rep"><div><h2>{H['rep_h']}</h2><p>{H['rep_p']}</p></div>
<ul class="ticks">{"".join(f"<li>{icon(i, 'i big')}{x}</li>" for i, x in H['rep'])}</ul></section>
<section class="ex"><div class="wrap"><h2>{H['ex_h']}</h2><p>{H['ex_p']}</p></div>
<ul class="sheets" tabindex="0" aria-label="{H['ex_h']}">{"".join(f'<li><a href="{pdf}#page={i}" target="_blank" rel="noopener"><img src="{asset(f"img/report/{lang}-{i}.webp")}" width="953" height="1346" loading="lazy" alt="{x}"></a></li>' for i, x in enumerate(H['ex_alt'], 1))}</ul>
<div class="wrap"><a class="btn" href="{pdf}" target="_blank" rel="noopener">{icon('file-pdf')}{H['ex_b']}</a></div></section>

<section class="how"><div class="wrap"><h2>{H['how_h']}</h2><ol>{"".join(f"<li>{icon(i, 'i big')}<h3>{a}</h3><p>{b}</p></li>" for i, a, b in H['how'])}</ol></div></section>

<section class="ig">{picture("wheel", "", "100vw", cls="bg")}<div class="wrap"><h2>{H['ig_h']}</h2><p>{H['ig_p']}</p><a class="btn" href="{C['instagram']}" rel="noopener" target="_blank">{icon('instagram-logo')}{H['ig_b']}</a></div></section>

<section class="s wrap two"><div><h2>{H['faq_h']}</h2>{faq_html.replace("<details>", "<details open>", 1)}
<div class="reach"><a class="ct" href="{TEL}">{icon('phone-call', 'i big')}<b>{C['phone']}</b></a><a class="ct" href="{MAIL}">{icon('envelope-simple', 'i big')}<span>{C['email']}</span></a></div></div>
<div class="box"><h2>{H['form_h']}</h2><p>{H['form_p']} <a href="{TEL}"><b>{C['phone']}</b></a></p>{form()}</div></section>"""
    pre = (f'<link rel="preload" as="image" href="{asset("img/ring/w0-1600.webp")}" imagesrcset="{asset("img/ring/w0-1600.webp")} 1600w, {asset("img/ring/w0-2400.webp")} 2400w" imagesizes="100vw" media="(min-width:1001px),(min-width:641px) and (max-height:480px)" fetchpriority="high">\n'
           f'<link rel="preload" as="image" href="{asset("img/ring/m0-750.webp")}" imagesrcset="{asset("img/ring/m0-750.webp")} 750w, {asset("img/ring/m0-1100.webp")} 1100w" imagesizes="100vw" media="(max-width:640px),(max-width:1000px) and (min-height:481px)" fetchpriority="high">\n')
    out = [dict(path="/", title=H["title"], desc=H["desc"], hero=hero, body=home, ld=[faq_ld], preload=pre)]
    if lang == "lt":
        out[0]["file"] = "index.html"

    # ---------- Paslaugos ----------
    P = t.SERVICES_PAGE
    out.append(dict(path="/paslaugos/", title=P["title"], desc=P["desc"], crumbs=[(u["services"], "/paslaugos/")], hero=ph(P["h1"], P["lead"], "three"),
                    body=f'<section class="s wrap">{cards("h2")}</section><section class="s wrap"><h2>{P["checks_h"]}</h2>{checks()}</section>{calc()}'))
    for (k, a, name_lt, base, ic), img in zip(SERVICE_LIST, ("front", "three", "rear", "light")):
        S, (n, price, text) = t.SVC_PAGES[k], t.SERVICES[k]
        q_html, q_ld = faq(S["faq"])
        offer = {"@type": "Offer", "priceCurrency": "EUR", "url": URL + loc(a, lang), "availability": "https://schema.org/InStock"}
        if price[0].isdigit():
            offer["price"] = price.split()[0]
        ld = [{"@type": "Service", "name": n, "serviceType": n, "description": S["desc"], "url": URL + loc(a, lang),
               "provider": {"@id": URL + "/#imone"}, "areaServed": {"@type": "Country", "name": u["country"]}, "offers": offer}, q_ld]
        blocks = "".join(f'<section><h2>{icon(i, "i big")}{h}</h2>{b.replace("{checks}", checks())}</section>' for i, h, b in S["body"])
        out.append(dict(path=a, title=S["title"], desc=S["desc"], ld=ld, crumbs=[(u["services"], "/paslaugos/"), (n, a)], hero=ph(n, S["lead"], img),
                        body=f"""<div class="wrap sv"><aside class="side">{icon(ic, "i big")}{tag(price)}{rows(S['facts'])}
<a class="btn" href="{order(k)}">{u['order']}{icon('arrow-right')}</a><a class="btn line" href="{TEL}">{icon('phone')}{C['phone']}</a></aside>
<div class="main">{blocks}<section><h2>{u['questions']}</h2>{q_html}</section></div></div>{calc(k) if base else ''}"""))

    # ---------- Kainos ----------
    P = t.PRICES
    q_html, q_ld = faq(P["faq"])
    table = "".join(f'<tr><td>{city(c)}</td><td>{f"{KM[c]} km" if KM[c] else P["here"]}</td><td>{150 + travel(KM[c])} €</td><td>{300 + travel(KM[c])} €</td></tr>' for c in TOWNS)
    others = "".join(f'<li><a href="{a}">{icon(ic, "i big")}<h3>{t.SERVICES[k][0]}</h3><p>{txt}</p><span class="go">{u["more"]}{icon("arrow-right")}</span></a></li>'
                     for (k2, txt) in P["other"] for (k, a, _, _, ic) in SERVICE_LIST if k == k2)
    out.append(dict(path="/kainos/", title=P["title"], desc=P["desc"], ld=[q_ld], crumbs=[(u["prices"], "/kainos/")], hero=ph(P["h1"], P["lead"], "wheel"),
                    body=f"""{calc(h=CA['h2'])}<section class="s wrap"><h2>{P['table_h']}</h2>
<div class="tbl"><table class="num"><thead><tr>{"".join(f"<th>{c}</th>" for c in P['cols'])}</tr></thead><tbody>{table}</tbody></table></div><p class="note">{P['note']}</p></section>
<section class="s wrap"><h2>{P['other_h']}</h2><ul class="cards duo">{others}</ul></section><section class="s wrap"><h2>{P['pay_h']}</h2>{q_html}</section>"""))

    # ---------- Patarimai ----------
    P, a = t.GUIDE, "/kaip-patikrinti-automobili/"
    art = "".join(f'<section><h2>{icon(i, "i big")}{h}</h2>{b}</section>' for i, h, b in P["parts"])
    out.append(dict(path=a, title=P["title"], desc=P["desc"], crumbs=[(P["crumb"], a)], hero=ph(P["h1"], P["lead"], "light"),
                    ld=[{"@type": "Article", "headline": P["h1"], "inLanguage": lang, "datePublished": "2026-12-24", "dateModified": C["updated_iso"],
                         "author": {"@id": URL + "/#imone"}, "publisher": {"@id": URL + "/#imone"}, "image": URL + "/img/og.jpg", "mainEntityOfPage": URL + loc(a, lang)}],
                    body=f"""<div class="wrap sv one"><div class="main guide">{art}<section class="last"><h2>{P['end_h']}</h2>{P['end']}
<div class="acts"><a class="btn" href="/paslaugos/vieno-automobilio-patikra/">{t.SERVICES['one'][0]}</a><a class="btn line" href="/kainos/">{u['prices']}</a></div></section></div></div>"""))

    # ---------- Kontaktai ----------
    P = t.CONTACT
    r = P["rows"]
    out.append(dict(path="/kontaktai/", title=P["title"], desc=P["desc"].format(phone=C["phone"]), nobar=True, crumbs=[(u["contact"], "/kontaktai/")], hero=ph(P["h1"], P["lead"], "rear"),
                    body=f"""<div class="wrap sv rev"><div class="main box">{form()}</div><aside class="side">
<a class="ct" href="{TEL}">{icon('phone-call', 'i big')}<b>{C['phone']}</b></a><a class="ct" href="{MAIL}">{icon('envelope-simple', 'i big')}<span>{C['email']}</span></a>
<a class="ct" href="{C['instagram']}" rel="noopener" target="_blank">{icon('instagram-logo', 'i big')}<span>Instagram</span></a><a class="ct" href="{C['facebook']}" rel="noopener" target="_blank">{icon('facebook-logo', 'i big')}<span>Facebook</span></a>
{rows([(r[0], r[1]), (r[2], C['legal_name']), (r[3], C['code']), (r[4], C['vat_code']), (r[5], C['address'])])}</aside></div>"""))

    msg = lambda path, P, acts, **kw: dict(path=path, title=P["title"], desc=P["h1"], index=False, hero=ph(P["h1"], P["lead"], "rear", f'<div class="acts">{acts}</div>'), body="", **kw)
    out.append(msg("/aciu/", t.THANKS, f'<a class="btn" href="{TEL}">{icon("phone-call")}{C["phone"]}</a><a class="btn line" href="{C["instagram"]}" rel="noopener" target="_blank">{icon("instagram-logo")}Instagram</a>'))

    # ---------- Teisiniai ----------
    for k, path in (("terms", "/paslaugu-teikimo-salygos/"), ("refund", "/grazinimo-politika/"), ("privacy", "/privatumo-politika/"), ("cookies", "/slapuku-politika/")):
        h1, desc = t.LEGAL[k]
        out.append(dict(path=path, title=f"{h1} | Autoinspect", desc=desc, crumbs=[(h1, path)], hero=ph(h1, f"{u['valid']} {u['updated_terms' if k == 'terms' else 'updated']}"),
                        body=f'<div class="wrap art legal">{f"<p class=sumup>{t.LEGAL_NOTE}</p>" if t.LEGAL_NOTE else ""}{(HERE / "legal" / lang / f"{k}.html").read_text()}</div>'))

    P = t.WITHDRAW
    out.append(dict(path="/atsisakyti-sutarties/", title=P["title"], desc=P["desc"], nobar=True, crumbs=[(P["crumb"], "/atsisakyti-sutarties/")], hero=ph(P["h1"], P["lead"]),
                    body=f"""<div class="wrap nar"><form class="form box" action="/send.php" method="post" data-ajax data-withdraw data-next="/atsisakyti-sutarties/gauta/">
<input type="hidden" name="form" value="atsisakymas"><input type="hidden" name="lang" value="{lang}"><input type="hidden" name="ts">
<div class="hp" aria-hidden="true"><label>{F['hp']}<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="w stack" data-step1><label class="fld">{P['name']}<input name="name" autocomplete="name" required maxlength="100"></label>
<label class="fld">{P['order']}<input name="order" required maxlength="300" placeholder="{P['order_ph']}"></label>
<label class="fld">{P['email']}<input name="email" type="email" autocomplete="email" required maxlength="150"></label>
<div><button class="btn" type="button" data-next-step hidden>{P['next']}</button></div></div>
<div class="w stack" data-step2><h2 tabindex="-1">{P['check']}</h2><p>{P['say']}</p>
<dl class="rows"><div><dt>{P['name']}</dt><dd data-echo="name"></dd></div><div><dt>{P['order_s']}</dt><dd data-echo="order"></dd></div><div><dt>{P['email_s']}</dt><dd data-echo="email"></dd></div></dl>
<p role="status" class="err" hidden></p>
<div class="acts"><button class="btn" type="submit">{P['confirm']}</button><button class="btn line" type="button" data-back>{P['back']}</button></div></div>
</form><p class="note">{P['note']}</p></div>"""))
    out.append(msg("/atsisakyti-sutarties/gauta/", t.WITHDRAWN, f'<a class="btn" href="/">{t.NOTFOUND["b"]}</a>'))
    out.append(msg("/404.html", t.NOTFOUND, f'<a class="btn" href="/">{t.NOTFOUND["b"]}</a><a class="btn line" href="/paslaugos/">{u["services"]}</a>', file="404.html"))
    return out
