"""Puslapių turinys."""
import json
from html import escape
from pathlib import Path

from build import C, MAIL, PLACES, TEL, URL, photo, travel

LEGAL = Path(__file__).parent / "legal"
SERVICES = [
    # raktas, pavadinimas, kaina, bazė skaičiuoklei, trumpai
    ("vieno-automobilio-patikra", "Vieno automobilio patikra", "150 €", 150,
     "Turite nusižiūrėję konkretų automobilį. Nuvažiuojame, patikriname ir pasakome, ar verta jį pirkti."),
    ("triju-automobiliu-patikra", "Trijų automobilių patikra", "300 €", 300,
     "Renkatės iš kelių variantų. Patikriname tris ir palyginame. Atskirai tai kainuotų 450 €."),
    ("automobilio-parinkimas", "Automobilio parinkimas", "500 €", None,
     "Pasakote biudžetą ir pageidavimus. Ieškome, atrenkame, tikriname ir deramės, kol randame tinkamą."),
    ("patikra-uzsienyje", "Patikra užsienyje", "Sutartinė", None,
     "Automobilis Vokietijoje, Belgijoje ar kitur. Nuvykstame ir patikriname prieš jums sumokant."),
]
CHECKS = [
    ("Kėbulas ir dažai", "Matuojame dažų storį ant kiekvienos detalės, žiūrime tarpus, varžtus, suvirinimo siūles ir rūdis."),
    ("Variklis", "Klausome šalto ir įšilusio variklio, ieškome skysčių nuotėkių, tikriname diržus, dūmus ir vibraciją."),
    ("Pavarų dėžė ir transmisija", "Vertiname perjungimus, trūkčiojimą, sankabą, pusašius ir pavaros garsus."),
    ("Važiuoklė ir stabdžiai", "Apžiūrime amortizatorius, šarnyrus, padangas, stabdžių diskus ir kaladėles."),
    ("Elektronika", "Įjungiame viską, kas įsijungia: langus, žibintus, kameras, klimatą, multimediją."),
    ("Kompiuterinė diagnostika", "Nuskaitome variklio, pavarų dėžės, ABS, oro pagalvių ir kitų blokų klaidas."),
    ("VIN ir komplektacija", "Sutikriname kėbulo numerį, metus, įrangą ir tai, kas parašyta skelbime."),
    ("Salonas", "Vertiname sėdynių, vairo ir pedalų nusidėvėjimą ir lyginame jį su rida."),
    ("Bandomasis važiavimas", "Tikriname, kaip automobilis traukia, stabdo, laiko kryptį ir ar kas nors beldžia."),
    ("Derybos", "Surastus trūkumus paverčiame argumentais ir kalbamės su pardavėju dėl kainos."),
]


def checks():
    rows = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in CHECKS)
    return f'<ol class="chk">{rows}</ol>'


def places_json():
    return ('<script type="application/json" id="places">'
            + json.dumps(PLACES, ensure_ascii=False, separators=(",", ":")) + "</script>"
            '<datalist id="miestai">' + "".join(f"<option>{escape(p)}</option>" for p, _ in PLACES[:62]) + "</datalist>")


def calc(fixed=None, title="Kiek kainuos jūsų patikra"):
    if fixed:
        s = next(x for x in SERVICES if x[0] == fixed)
        svc = f'<input type="hidden" name="calc-service" value="{s[1]}" data-base="{s[3]}">'
    else:
        svc = ('<label>Paslauga<select name="calc-service">'
               + "".join(f'<option value="{s[1]}" data-base="{s[3]}">{s[1]}</option>' for s in SERVICES if s[3])
               + "</select></label>")
    base = 150 if not fixed else s[3]
    return f"""<div class="calc" data-calc>
<div class="fields"><h2>{title}</h2>{svc}
<label>Kur stovi automobilis<input name="calc-city" list="miestai" autocomplete="off" placeholder="Pvz., Kaunas"></label></div>
<div class="res" aria-live="polite"><p class="out" data-price>{base} €</p>
<p class="info" data-info>Įrašykite miestą ir pamatysite kainą su kelione.</p>
<a class="btn" data-order data-href="/kontaktai/" href="/kontaktai/#uzklausa">Užsakyti už šią kainą</a></div>
</div>{places_json()}"""


def rows(items):
    return "<dl class=rows>" + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"


def faq(items):
    html = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"
    return html, {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


# ---------- Pradžia ----------
HOME_FAQ, HOME_FAQ_LD = faq([
    ("Ar man reikia dalyvauti patikroje?", "Nereikia. Su pardavėju susitariame patys, o po apžiūros paskambiname ir viską papasakojame. Jei norite atvažiuoti, prašom."),
    ("Kaip greitai gausiu ataskaitą?", "Paskambiname iškart po apžiūros. PDF ataskaita paprastai pasiekia jus per 30 minučių–3 valandas."),
    ("O jei automobilį parduos anksčiau, nei atvažiuosite?", "Avansas lieka jums. Atsiųskite kito automobilio skelbimą per 60 dienų ir įskaitysime jį į naują patikrą."),
    ("Ar tikrinate elektromobilius ir hibridus?", "Taip. Apžiūrime kėbulą, važiuoklę ir saloną, nuskaitome klaidas. Kiek duomenų apie bateriją pavyks gauti, priklauso nuo modelio, todėl atsiųskite skelbimą ir pasakysime iš anksto."),
    ("Ar galite garantuoti, kad automobilis nesuges?", "Tokios garantijos niekas sąžiningai duoti negali. Automobilio neardome, todėl vertiname tai, ką galima nustatyti apžiūra, matavimais, diagnostika ir važiuojant."),
    ("Kada reikia mokėti?", "Suderinus apžiūrą sumokate avansą, vieno automobilio patikrai tai 50 €. Likutį pervedate gavę ataskaitą ir sąskaitą."),
])

HOME = f"""
<section class="hero">
<div class="txt"><h1>Automobilio patikra prieš perkant</h1>
<p class="lead">Nuvažiuojame pas pardavėją bet kurioje Lietuvos vietoje, patikriname automobilį ir paskambiname jums dar stovėdami šalia jo. Tada atsiunčiame PDF ataskaitą su nuotraukomis ir vaizdo įrašais.</p>
<div class="acts"><a class="btn" href="/kontaktai/#uzklausa">Užsakyti patikrą</a><a class="btn line" href="{TEL}">Skambinti</a></div>
<p class="from"><b>150 €</b> su PVM. Vilniuje kelionė įskaičiuota.</p></div>
<figure>{photo('audi-341', 'Dažų storio matuoklis prie raudono „Audi A6“ galinio sparno rodo 341 mikroną', '(max-width:900px) 100vw, 58vw', eager=True)}
<figcaption><span>„Audi A6“, galinis sparnas<br>Gamyklinių dažų storis dažniausiai būna 80–180 µm</span><b>341 µm</b></figcaption></figure>
</section>

<section class="s wrap" id="atvejai">
<h2>Šis „Audi“ atrodė tvarkingas</h2>
<div class="case">
<div class="ph1">{photo('audi-priekis', 'Raudonas „Audi A6“ universalas aikštelėje prieš patikrą', '(max-width:900px) 100vw, 60vw')}</div>
<div><p>Graži spalva, juodi ratai, apie 170 000 km rida. Matuoklis parodė, kad perdažytas visas automobilis. Apžiūrėję iš arčiau radome išpjautą ir naujai įvirintą galinį sparną.</p>
{rows([("Kėbulas", "Perdažytas visas"), ("Galinis kairys sparnas", "Išpjautas, įvirintas kitas"), ("Istorija", "Patvirtinta rimta avarija"), ("Mūsų rekomendacija", "<strong class=no>Nepirkti</strong>")])}</div>
</div>
<div class="trio">
<figure>{photo('audi-363', 'Matuoklis prie „Audi A6“ variklio dangčio rodo 363 mikronus', '(max-width:600px) 100vw, 33vw')}<figcaption>Variklio dangtis, 363 µm</figcaption></figure>
<figure>{photo('audi-267', 'Matuoklio ekrane 267 mikronai', '(max-width:600px) 100vw, 33vw')}<figcaption>Kita detalė, 267 µm</figcaption></figure>
<figure>{photo('audi-varztas', 'Galinio dangčio tvirtinimo varžtas po dažų sluoksniu', '(max-width:600px) 100vw, 33vw')}<figcaption>Galinio dangčio tvirtinimas iš vidaus</figcaption></figure>
</div>
<p class="more"><a href="/patikrinti-automobiliai/">Daugiau mūsų patikrintų automobilių</a></p>
</section>

<section class="s wrap" id="paslaugos">
<h2>Paslaugos ir kainos</h2>
<ul class="svc">{"".join(f'<li><a href="/paslaugos/{k}/"><h3>{n}</h3><p>{d}</p><b>{pr}</b></a></li>' for k, n, pr, _, d in SERVICES)}</ul>
</section>

<section class="dark"><div class="wrap">{calc()}</div></section>

<section class="s wrap">
<h2>Ką patikriname</h2>
{checks()}
</section>

<section class="s wrap split">
<div><h2>Ką gaunate</h2>
<p>Patikrą pildome savo programėlėje tiesiai prie automobilio, todėl nuotraukos ir pastabos iš karto atsiduria ataskaitoje. Prie kiekvieno punkto matote būseną: tvarkoje, mažas defektas, rimtas defektas arba reikia remonto.</p>
<p>Pabaigoje rasite inspektoriaus išvadą ir rekomendaciją, ar verta pirkti. Ataskaitą galite parodyti pardavėjui, servisui ar šeimai.</p>
{rows([("Skambutis", "Iškart po apžiūros"), ("PDF ataskaita", "Per 30 min.–3 val."), ("Nuotraukos ir vaizdo įrašai", "Įskaičiuota"), ("Derybos su pardavėju", "Įskaičiuota")])}</div>
<figure>{photo('lexus-salonas', '„Lexus IS“ salonas patikros metu, prie diagnostikos jungties prijungtas skaitytuvas', '(max-width:900px) 100vw, 48vw')}<figcaption>„Lexus IS 350“ patikra. Prijungtas skaitytuvas parodė, kad visos klaidos prieš apžiūrą buvo ištrintos.</figcaption></figure>
</section>

<section class="s wrap">
<h2>Kaip užsakyti</h2>
<ol class="steps">
<li><h3>Atsiunčiate skelbimą</h3><p>Užtenka nuorodos ir miesto. Patvirtiname kainą ir pasakome, kada galime važiuoti.</p></li>
<li><h3>Susitariame su pardavėju</h3><p>Skambiname jam patys. Kai laikas aiškus, sumokate avansą.</p></li>
<li><h3>Tikriname ir skambiname</h3><p>Apžiūra trunka 1–2 valandas. Po jos iš karto išgirstate, ką radome.</p></li>
<li><h3>Gaunate ataskaitą</h3><p>Atsiunčiame PDF ir sąskaitą. Jei tariatės dėl kainos, padedame derėtis.</p></li>
</ol>
</section>

<section class="s wrap split top-al"><div><h2>Klausimai prieš užsakant</h2><p>Neradote atsakymo? Skambinkite <a href="{TEL}">{C['phone']}</a>.</p></div>{HOME_FAQ}</section>
"""

# ---------- Paslaugos ----------


def service(key, h1, title, desc, lead, body, facts, use_calc=False, questions=(), crumb=None):
    s = next(x for x in SERVICES if x[0] == key)
    path = f"/paslaugos/{key}/"
    q_html, q_ld = faq(list(questions))
    offer = {"@type": "Offer", "priceCurrency": "EUR", "url": URL + path, "availability": "https://schema.org/InStock"}
    if s[2] != "Sutartinė":
        offer["price"] = s[2].split()[0]
    ld = [{"@type": "Service", "name": s[1], "serviceType": s[1], "description": desc, "url": URL + path,
           "provider": {"@id": URL + "/#imone"}, "areaServed": {"@type": "Country", "name": "Lietuva"}, "offers": offer}, q_ld]
    order = f"/kontaktai/?paslauga={s[1].replace(' ', '%20')}#uzklausa"
    side = (f'<p class="price">{s[2]}</p>' + rows(facts)
            + f'<a class="btn" href="{order}">Užsakyti</a><a class="btn line" href="{TEL}">Skambinti</a>')
    html = f"""<div class="wrap"><div class="ph"><h1>{h1}</h1><p class="lead">{lead}</p></div>
<div class="sv"><div class="main">{body}<section><h2>Klausimai</h2>{q_html}</section></div><aside class="side">{side}</aside></div></div>
{f'<section class="dark"><div class="wrap">{calc(key)}</div></section>' if use_calc else ''}"""
    return dict(path=path, title=title, desc=desc, body=html, ld=ld,
                crumbs=[("Paslaugos", "/paslaugos/"), (crumb or s[1], path)])


ONE = service(
    "vieno-automobilio-patikra", "Vieno automobilio patikra",
    "Vieno automobilio patikra prieš perkant, 150 € | Autoinspect",
    "Atvykstame pas pardavėją, patikriname kėbulą, variklį, elektroniką ir važiuojame. Skambutis iš karto, PDF ataskaita per 30 min.–3 val. Kaina 150 € su PVM.",
    "Radote automobilį ir norite žinoti, kas slypi po gražiomis nuotraukomis. Pažiūrėsime vietoje jūsų.",
    f"""<section><h2>Kas įeina</h2>{checks()}</section>
<section><h2>Ko reikia iš jūsų</h2><p>Skelbimo nuorodos ir miesto. Jei jau kalbėjote su pardavėju, pasakykite, ką jis pažadėjo, ir patikrinsime būtent tai. Toliau skambiname, deriname laiką ir važiuojame mes.</p>
<p>Tikriname pas privatų pardavėją, turguje, aikštelėje ir salone. Kaina visur vienoda.</p></section>
<section><h2>Kada patikra būna trumpesnė</h2><p>Kartais pardavėjas neleidžia važiuoti arba prisijungti prie automobilio kompiuterio. Kartais automobilis purvinas ar jau sutemę. Tokiu atveju patikriname viską, ką galima, o likusias vietas ataskaitoje pažymime kaip nepatikrintas.</p></section>""",
    [("Apžiūra", "1–2 val."), ("Ataskaita", "30 min.–3 val."), ("Avansas", "50 €"), ("Kelionė Vilniuje", "Įskaičiuota"), ("Toliau nei 25 km", "+50 € už 100 km")],
    True,
    [("Ar kaina tokia pati prabangiam automobiliui?", "Taip, 150 € galioja visoms markėms. Papildomai gali kainuoti tik kelionė už Vilniaus."),
     ("Ar galite patikrinti šiandien?", "Priklauso nuo miesto ir nuo to, ar pardavėjas gali parodyti automobilį. Paskambinkite ir iš karto pasakysime artimiausią laiką."),
     ("Ar reikia pasirašyti sutartį?", "Vieno automobilio patikrai atskiros sutarties nereikia. Sąlygas ir kainą patvirtiname žinute arba el. paštu.")])

THREE = service(
    "triju-automobiliu-patikra", "Trijų automobilių patikra",
    "Trijų automobilių patikra ir palyginimas, 300 € | Autoinspect",
    "Patikriname tris jūsų pasirinktus automobilius ir palyginame, kuris geriausias. 300 € su PVM vietoj 450 €, trys PDF ataskaitos su nuotraukomis.",
    "Kai skelbimai panašūs, o kainos skiriasi keliais šimtais eurų, lengviausia spręsti pamačius tris ataskaitas šalia.",
    """<section><h2>Kaip tai veikia</h2><p>Atsiunčiate tris skelbimus iš karto arba po vieną. Kiekvieną automobilį tikriname visa apimtimi, kaip ir užsakius vieną patikrą: nuo dažų storio iki bandomojo važiavimo.</p>
<p>Gaunate tris atskiras ataskaitas ir vieną aiškų palyginimą: kurį verta pirkti, kurį tik nusiderėjus, o kurį geriau palikti kitam.</p></section>
<section><h2>Kodėl trys, o kaina kaip už du</h2><p>Aplankyti kelis pardavėjus viena kelione pigiau ir mums. Todėl tris automobilius tikriname už 300 €, nors atskirai kainuotų 450 €.</p></section>
<section><h2>Jei jau pirmas tinka</h2><p>Taip nutinka. Pasakykite, kad likusių tikrinti nebereikia, ir sutarsime dėl pinigų pagal tai, kiek darbo jau atlikta. Tvarka surašyta <a href="/grazinimo-politika/">grąžinimo politikoje</a>.</p></section>""",
    [("Trukmė", "1–2 dienos"), ("Avansas", "150 €"), ("Likutis", "150 € gavus ataskaitas"), ("Kelionė Vilniuje", "Įskaičiuota"), ("Toliau nei 25 km", "+50 € už 100 km")],
    True,
    [("Ar automobiliai turi būti tame pačiame mieste?", "Nebūtinai. Jei jie skirtinguose miestuose, kelionės kainą suskaičiuojame ir patvirtiname prieš pradėdami."),
     ("Ar galiu pakeisti vieną iš trijų automobilių?", "Taip, kol jo dar nepatikrinome. Atsiųskite kitą skelbimą."),
     ("Ar reikia rinktis visus tris iš karto?", "Ne. Galite pradėti nuo vieno, o kitus atsiųsti vėliau.")])

PICK = service(
    "automobilio-parinkimas", "Automobilio parinkimas",
    "Automobilio parinkimas pagal biudžetą, 500 € | Autoinspect",
    "Surandame automobilį pagal jūsų biudžetą ir pageidavimus, patikriname variantus ir deramės su pardavėju. Kaina 500 € su PVM, rašytinė sutartis.",
    "Neturite laiko naršyti skelbimų ir važinėti po aikšteles. Pasakote, ko reikia, o ieškome mes.",
    """<section><h2>Nuo ko pradedame</h2><p>Susiskambiname ir išsiaiškiname, kam automobilis skirtas: miestui, šeimai, darbui ar ilgoms kelionėms. Užrašome biudžetą, kėbulą, variklį, pavarų dėžę, metus ir dalykus, dėl kurių nesiderėsite. Jei už tokią sumą gero varianto rinkoje nėra, pasakome iš karto.</p></section>
<section><h2>Ką darome toliau</h2><p>Kasdien peržiūrime skelbimus, skambiname pardavėjams ir atmetame tuos, kurie neatsako į paprastus klausimus. Likusius aptariame su jumis. Pasirinktus tikriname visa apimtimi. Patikrų skaičius į kainą įskaičiuotas, papildomai apmokate tik kurą.</p>
<p>Radę tinkamą, atsiunčiame ataskaitą ir deramės su pardavėju. Galutinį sprendimą priimate jūs ir automobilį perkate tiesiogiai iš savininko.</p></section>
<section><h2>Sutartis</h2><p>Prieš pradėdami pasirašome sutartį. Joje surašyti jūsų kriterijai, kaina, kuro apmokėjimas ir tai, kas vyksta, jei persigalvojate.</p></section>""",
    [("Paieška", "Dažniausiai 1–4 savaitės"), ("Avansas", "250 €"), ("Kuras", "Atskirai"), ("Patikros", "Įskaičiuotos"), ("Sutartis", "Rašytinė")],
    False,
    [("Koks biudžetas yra per mažas?", "Griežtos ribos nėra. Paskambinkite ir pasakysime, ko už jūsų sumą realu tikėtis."),
     ("Ar ieškote ir užsienyje?", "Pirmiausia Lietuvoje. Jei verta žiūrėti užsienyje, kelionę ir kainą suderiname atskirai."),
     ("Kas nutinka, jei automobilio nerandate?", "Peržiūrime kriterijus kartu su jumis ir ieškome toliau. Sutartį galite nutraukti bet kada ir sumokėti tik už atliktą darbą.")])

ABROAD = service(
    "patikra-uzsienyje", "Automobilio patikra užsienyje",
    "Automobilio patikra užsienyje prieš perkant | Autoinspect",
    "Patikriname automobilį Vokietijoje, Belgijoje, Nyderlanduose, Lenkijoje ir kitose šalyse, kol dar nesumokėjote. Kaina pagal šalį ir maršrutą, rašytinė sutartis.",
    "Pigesnis skelbimas Vokietijoje kartais brangiai kainuoja. Nuvykstame ir patikriname, kol pinigai dar pas jus.",
    """<section><h2>Kada to verta</h2><p>Kai perkate brangesnį ar retesnį automobilį, kai pardavėjas atsiunčia tik kelias nuotraukas arba prašo rezervacijos mokesčio. Prieš važiuodami patys paskambiname ir užduodame klausimus. Neretai to pakanka suprasti, kad vykti neverta.</p></section>
<section><h2>Kaip susidaro kaina</h2><p>Ją sudaro patikra ir kelionės išlaidos: kuras arba lėktuvo bilietai, nakvynė, vietinis transportas. Sumą suskaičiuojame prieš kelionę ir surašome į sutartį. Bilietų neperkame, kol jų nepatvirtinate.</p></section>
<section><h2>Apimtis tokia pati</h2><p>Dažų storis, variklis, pavarų dėžė, važiuoklė, diagnostika, VIN, salonas ir bandomasis važiavimas. Po apžiūros paskambiname, o tą pačią dieną atsiunčiame ataskaitą su nuotraukomis ir vaizdo įrašais.</p></section>""",
    [("Kaina", "Pagal šalį ir maršrutą"), ("Sutartis", "Rašytinė"), ("Kelionės išlaidos", "Suderinamos iš anksto")],
    False,
    [("Į kurias šalis vykstate?", "Dažniausiai į ES šalis. Atsiųskite skelbimą ir pasakysime, ar galime ir kiek tai kainuotų."),
     ("Ar parvairuosite automobilį į Lietuvą?", "Tai atskiras susitarimas. Pasakykite apie tai iš karto, kad įtrauktume į maršrutą ir sutartį.")])

SERVICES_PAGE = dict(
    path="/paslaugos/", title="Automobilių patikros paslaugos ir kainos | Autoinspect",
    desc="Vieno automobilio patikra 150 €, trijų 300 €, automobilio parinkimas 500 €, patikra užsienyje pagal susitarimą. Kainos su PVM, dirbame visoje Lietuvoje.",
    crumbs=[("Paslaugos", "/paslaugos/")],
    body=f"""<div class="wrap"><div class="ph"><h1>Paslaugos</h1><p class="lead">Pasirinkite pagal tai, kiek jau nuspręsta: turite vieną automobilį, kelis variantus ar tik biudžetą.</p></div>
<ul class="svc big">{"".join(f'<li><a href="/paslaugos/{k}/"><h2>{n}</h2><p>{d}</p><b>{pr}</b></a></li>' for k, n, pr, _, d in SERVICES)}</ul>
<section class="s"><h2>Kas įeina į kiekvieną patikrą</h2>{checks()}</section></div>
<section class="dark"><div class="wrap">{calc()}</div></section>""")

# ---------- Kainos ----------
CITIES = [p for p in PLACES if p[0] in {"Vilnius", "Kaunas", "Klaipėda", "Šiauliai", "Panevėžys", "Alytus", "Marijampolė", "Mažeikiai", "Jonava",
          "Utena", "Kėdainiai", "Telšiai", "Tauragė", "Ukmergė", "Plungė", "Palanga", "Visaginas", "Kretinga", "Radviliškis", "Druskininkai",
          "Trakai", "Elektrėnai", "Rokiškis", "Biržai", "Šilutė", "Jurbarkas"}]
PRICE_FAQ, PRICE_FAQ_LD = faq([
    ("Kaip skaičiuojate kelionę?", "Vilniuje ir 25 km aplink jį kelionė įskaičiuota. Toliau pridedame 50 € už kiekvieną pradėtą 100 km į vieną pusę. Už grįžimą nemokate."),
    ("Ar kaina su PVM?", "Taip, visos svetainėje nurodytos kainos yra su PVM. Gausite sąskaitą faktūrą."),
    ("Ar kaina gali pasikeisti po patikros?", "Ne. Galutinę kainą patvirtiname prieš užsakymą. Papildomos išlaidos galimos tik jums sutikus."),
])
PRICES = dict(
    path="/kainos/", title="Automobilio patikros kaina Vilniuje, Kaune, Klaipėdoje | Autoinspect",
    desc="Automobilio patikra Vilniuje 150 €, Kaune ir Panevėžyje 200–250 €, Klaipėdoje 300 €. Skaičiuoklė visai Lietuvai, kainos su PVM ir kelione.",
    crumbs=[("Kainos", "/kainos/")], ld=[PRICE_FAQ_LD],
    body=f"""<div class="wrap"><div class="ph"><h1>Kiek kainuoja automobilio patikra</h1><p class="lead">Patikra kainuoja 150 €, trijų automobilių patikra 300 €. Prie jų prisideda kelionė, jei automobilis toliau nei 25 km nuo Vilniaus.</p></div></div>
<section class="dark"><div class="wrap">{calc(title="Suskaičiuokite savo kainą")}</div></section>
<div class="wrap"><section class="s"><h2>Kaina pagal miestą</h2>
<div class="tbl"><table class="num"><thead><tr><th>Miestas</th><th>Nuo Vilniaus</th><th>Vienas automobilis</th><th>Trys automobiliai</th></tr></thead><tbody>
{"".join(f"<tr><td>{c}</td><td>{f'{km} km' if km else 'Vietoje'}</td><td>{150 + travel(km)} €</td><td>{300 + travel(km)} €</td></tr>" for c, km in CITIES)}
</tbody></table></div><p class="note">Atstumai apytiksliai, keliais. Trijų automobilių kaina galioja, kai visi trys stovi tame pačiame mieste ar pakeliui. Galutinę kainą patvirtiname prieš užsakymą.</p></section>
<section class="s"><h2>Kitos paslaugos</h2>{rows([("<a href='/paslaugos/automobilio-parinkimas/'>Automobilio parinkimas</a>", "500 €, kuras atskirai"), ("<a href='/paslaugos/patikra-uzsienyje/'>Patikra užsienyje</a>", "Pagal šalį ir maršrutą")])}</section>
<section class="s"><h2>Apie mokėjimą</h2>{PRICE_FAQ}</section></div>""")
assert 150 + travel(101) == 200 and 150 + travel(136) == 250 and 150 + travel(308) == 300

# ---------- Patikrinti automobiliai ----------


def case(id_, name, img, alt, text, items, ok):
    verdict = f'<strong class="{ok[0]}">{ok[1]}</strong>'
    return f"""<article class="case" id="{id_}"><div class="ph1">{photo(img, alt, '(max-width:900px) 100vw, 55vw')}</div>
<div><h2>{name}</h2><p>{text}</p>{rows(items + [("Išvada", verdict)])}</div></article>"""


CASES = dict(
    path="/patikrinti-automobiliai/", title="Patikrinti automobiliai: ką radome per apžiūras | Autoinspect",
    desc="Šeši mūsų patikrinti automobiliai: Audi A6, Lexus IS 350, Ford Mustang, Volvo XC40, BMW 530e. Nuotraukos, rasti defektai ir ką patarėme pirkėjui.",
    crumbs=[("Patikrinti automobiliai", "/patikrinti-automobiliai/")],
    body=f"""<div class="wrap"><div class="ph"><h1>Patikrinti automobiliai</h1><p class="lead">Tikros mūsų patikros. Numerius ir žmones paslėpėme, radinių nepagražinome.</p></div>
{case("audi-a6-c7", "„Audi A6 C7“, apie 170 000 km", "audi-galas", "Raudonas „Audi A6“ iš galo", "Iš išorės tvarkingas ir gražiai prižiūrėtas. Matuoklis ant visų detalių rodė per storą sluoksnį, vietomis virš 360 µm.", [("Kėbulas", "Perdažytas visas"), ("Galinis kairys sparnas", "Išpjautas, įvirintas kitas"), ("Istorija", "Rimta avarija patvirtinta")], ("no", "Nepirkti"))}
{case("lexus-is350", "„Lexus IS 350 F Sport“", "lexus", "Pilkas „Lexus IS 350“ lietingą dieną", "Prijungus diagnostiką paaiškėjo, kad visos klaidos prieš apžiūrą buvo ištrintos. Apžiūrėjus vietoje jų atsirado nemažai kitų pastabų.", [("Priekinės kaladėlės", "Visiškai nudilusios"), ("Akumuliatorius", "Netinkamas šiam modeliui"), ("Kairys sparnas ir bamperis", "Nelygus tarpas"), ("Galinis žibintas", "Drėgmė viduje"), ("Ratų arkos", "Laisvi pasparniai")], ("mid", "Daug paslėptų trūkumų"))}
{case("ford-mustang", "„Ford Mustang“ 3.7 V6, 2015 m.", "mustang", "Tamsiai raudonas „Ford Mustang“ servise", "Atvežtas iš JAV po avarijos. Patikrą užsakė klientas iš užsienio. Jam parengėme 137 puslapių ataskaitą su nuotraukomis.", [("Kėbulas", "Perdažytos detalės, glaistas"), ("Bamperiai", "Prastai sureguliuoti"), ("Priekinis sparnas", "Neoriginalus"), ("Variklis ir pavarų dėžė", "Tvarkoje")], ("yes", "Galima pirkti žinant istoriją"))}
{case("volvo-xc40", "„Volvo XC40“", "volvo", "Pilkas „Volvo XC40“ pardavimo aikštelėje", "Tvarkingas automobilis su dviem pastabomis, kurias verta žinoti prieš derybas.", [("Stabdžiai", "Reikia aptarnauti"), ("Lietaus jutiklis", "Neveikia"), ], ("yes", "Bendra būklė gera"))}
{case("bmw-530e", "„BMW 530e“ universalas, 2022 m.", "bmw", "Tamsiai pilkas „BMW 530e“ universalas Vilniuje", "Įkraunamas hibridas, tikrintas Vilniuje. Rimtų trūkumų neradome.", [("Kėbulas ir mechanika", "Be rimtų defektų")], ("yes", "Pirkti"))}
<section class="s"><h2>„Audi A6“ 3.0 TDI quattro, 2018 m., apie 177 000 km</h2><p>Vienos aiškios išvados čia nebuvo. Nusprendėme, kad prieš perkant verta patikrinti giliau.</p>{rows([("Priekinis kairys sparnas", "Perdažytas"), ("Galinis sparnas", "Yra glaisto"), ("Galinio dangčio stiklas", "Keistas"), ("Pusašio šarnyras", "Girdimas garsas"), ("EGR", "Reikia papildomos patikros"), ("Išvada", '<strong class="mid">Svarstyti po papildomos patikros</strong>')])}</section>
<p class="more"><a class="btn" href="/kontaktai/#uzklausa">Užsakyti savo automobilio patikrą</a></p></div>""")

# ---------- Patarimai ----------
GUIDE = dict(
    path="/kaip-patikrinti-automobili/", title="Kaip patikrinti automobilį prieš perkant: sąrašas | Autoinspect",
    desc="Ką pasižiūrėti pačiam prieš perkant naudotą automobilį: dokumentai, dažų storis, šaltas variklis, diagnostika, bandomasis važiavimas ir klausimai pardavėjui.",
    crumbs=[("Kaip patikrinti automobilį", "/kaip-patikrinti-automobili/")],
    ld=[{"@type": "Article", "headline": "Kaip patikrinti automobilį prieš perkant", "inLanguage": "lt", "datePublished": C["updated_iso"], "dateModified": C["updated_iso"],
         "author": {"@id": URL + "/#imone"}, "publisher": {"@id": URL + "/#imone"}, "image": URL + "/img/foto/audi-363-1024.webp", "mainEntityOfPage": URL + "/kaip-patikrinti-automobili/"}],
    body=f"""<div class="wrap"><div class="ph"><h1>Kaip patikrinti automobilį prieš perkant</h1><p class="lead">Dalį prastų variantų galite atmesti patys, per dvidešimt minučių ir be įrankių. Štai tvarka, kuria žiūrime mes.</p></div>
<div class="art">
<h2>Dar nevažiuojant</h2>
<p>Paprašykite VIN numerio. Jei pardavėjas jo neduoda, važiuoti neverta. Pagal VIN pasitikrinkite istoriją ir palyginkite ridą su ankstesniais įrašais. Lietuvoje registruoto automobilio pardavėjas turi turėti savininko deklaravimo kodą (SDK), jį galite paprašyti parodyti.</p>
<p>Paklauskite tiesiai: kas perdažyta, kada keistas tepalas, kodėl parduodate, ar galėsiu prisijungti prie automobilio kompiuterio. Atsakymus užsirašykite. Vietoje bus lengviau pastebėti, kas nesutampa.</p>
<h2>Kėbulas</h2>
<figure>{photo('audi-363', 'Dažų storio matuoklis prie variklio dangčio', '(max-width:900px) 100vw, 760px')}<figcaption>363 µm ant variklio dangčio. Toks skaičius reiškia, kad detalė dažyta dar kartą.</figcaption></figure>
<p>Atsistokite prie automobilio kampo ir pažiūrėkite išilgai šono. Perdažyta detalė dažnai atspindi kitaip. Palyginkite tarpus tarp durų, sparnų ir dangčių kairėje ir dešinėje. Pažiūrėkite į variklio dangčio ir sparnų varžtus: nubraukti dažai rodo, kad detalė buvo nuimta.</p>
<p>Gamyklinių dažų storis dažniausiai yra 80–180 mikronų, nors priklauso nuo markės. Viena perdažyta detalė dar nėra bėda. Bėda, kai stora visur arba kai ant vienos vietos yra keli šimtai mikronų ir daugiau, nes ten greičiausiai glaistas.</p>
<h2>Variklis</h2>
<p>Susitarkite, kad variklis būtų šaltas. Uždėkite ranką ant dangčio, kai atvažiuojate. Šiltas variklis slepia sunkų užvedimą, barškėjimą ir dūmus. Užvedę pasiklausykite pirmų sekundžių, atsukite tepalo dangtelį ir pažiūrėkite po automobiliu.</p>
<h2>Diagnostika</h2>
<p>Pigus skaitytuvas parodys tik dalį klaidų. Svarbiausia atkreipti dėmesį, ar klaidos nebuvo ištrintos ką tik prieš jums atvykstant. Tai rodo neužbaigti savikontrolės testai ir trumpas nuvažiuotas atstumas nuo trynimo.</p>
<h2>Važiavimas</h2>
<p>Važiuokite bent penkiolika minučių: mieste, greičiau ir per nelygumus. Išjunkite muziką. Stabdydami tiesiame kelyje trumpam atleiskite vairą ir žiūrėkite, ar netraukia į šoną. Automatinė dėžė turi perjungti be smūgių ir šalta, ir įšilusi.</p>
<h2>Salonas ir rida</h2>
<p>Nutrintas vairas, blizgantys pedalai ir įdubusi sėdynė su 120 000 km rida nedera. Įjunkite kiekvieną mygtuką: langus, šildymą, kamerą, kondicionierių. Smulkūs gedimai naujesniame automobilyje neretai kainuoja daugiau nei stabdžiai.</p>
<h2>Kada kviesti mus</h2>
<p>Kai automobilis praėjo jūsų patikrą ir jau galvojate apie avansą pardavėjui. Tada verta skirti 150 € ir sužinoti tai, ko be matuoklio, diagnostikos ir patirties nesimato. <a href="/paslaugos/vieno-automobilio-patikra/">Kaip vyksta patikra</a>, <a href="/kainos/">kiek kainuotų jūsų mieste</a>.</p>
</div></div>""")

# ---------- Kontaktai ----------
CONTACT = dict(
    path="/kontaktai/", title="Kontaktai ir patikros užsakymas | Autoinspect",
    desc=f"Užsakykite automobilio patikrą: skambinkite {C['phone']} arba atsiųskite skelbimo nuorodą. Dirbame visoje Lietuvoje. MB Autoinspect rekvizitai.",
    crumbs=[("Kontaktai", "/kontaktai/")], nobar=True,
    body=f"""<div class="wrap"><div class="ph"><h1>Užsakyti patikrą</h1><p class="lead">Atsiųskite skelbimą, o mes atsakysime su kaina ir artimiausiu laiku. Skubate? Skambinkite.</p></div>
<div class="sv rev"><form class="form" id="uzklausa" action="/send.php" method="post" data-ajax data-next="/aciu/">
<input type="hidden" name="form" value="uzklausa"><input type="hidden" name="ts"><input type="hidden" name="source">
<div class="hp" aria-hidden="true"><label>Svetainė<input name="website" tabindex="-1" autocomplete="off"></label></div>
<label>Telefonas<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="40" placeholder="+370"></label>
<label>Vardas<input name="name" autocomplete="name" maxlength="100"></label>
<label class="w">Paslauga<select name="service">{"".join(f"<option>{s[1]}</option>" for s in SERVICES)}<option>Dar nežinau</option></select></label>
<label class="w">Skelbimo nuoroda<input name="link" inputmode="url" autocomplete="off" maxlength="1000" placeholder="Autoplius, Autogidas, mobile.de"></label>
<label>Miestas, kur stovi automobilis<input name="city" autocomplete="off" maxlength="100"></label>
<label>El. paštas ataskaitai<input name="email" type="email" autocomplete="email" maxlength="150"></label>
<label class="w">Ką dar turėtume žinoti<textarea name="message" maxlength="4000"></textarea></label>
<p class="note w">Būtinas tik telefonas. Užklausa nieko nekainuoja ir neįpareigoja. Kaip saugome duomenis, rašome <a href="/privatumo-politika/">privatumo politikoje</a>.</p>
<p role="status" class="w" hidden></p>
<div class="w"><button class="btn" type="submit">Siųsti užklausą</button></div></form>
<div class="info-c"><p class="price"><a href="{TEL}">{C['phone']}</a></p><p><a href="{MAIL}">{C['email']}</a></p>
{rows([("Dirbame", "Visoje Lietuvoje"), ("Įmonė", C['legal_name']), ("Įmonės kodas", C['code']), ("PVM kodas", C['vat_code']), ("Buveinė", C['address'])])}
<p><a href="{C['facebook']}" rel="noopener" target="_blank">Facebook</a> <a href="{C['instagram']}" rel="noopener" target="_blank">Instagram</a></p></div></div></div>""")

THANKS = dict(path="/aciu/", title="Užklausa išsiųsta | Autoinspect", desc="Gavome jūsų užklausą.", index=False,
              body=f"""<div class="wrap"><div class="ph"><h1>Gavome jūsų užklausą</h1><p class="lead">Peržiūrėsime skelbimą ir susisieksime nurodytu telefonu. Jei automobilį gali greitai nupirkti kiti, paskambinkite iš karto.</p>
<div class="acts"><a class="btn" href="{TEL}">{C['phone']}</a><a class="btn line" href="/patikrinti-automobiliai/">Pažiūrėti patikrintus automobilius</a></div></div></div>""")

WITHDRAW = dict(
    path="/atsisakyti-sutarties/", title="Atsisakyti sutarties čia | Autoinspect", nobar=True,
    desc="Sutarties atsisakymas internetu per 14 dienų. Patvirtinimą su data ir laiku iš karto atsiunčiame el. paštu.", crumbs=[("Atsisakyti sutarties", "/atsisakyti-sutarties/")],
    body=f"""<div class="wrap"><div class="ph"><h1>Atsisakyti sutarties čia</h1><p class="lead">Jei sutartį sudarėte nuotoliniu būdu, per 14 dienų galite jos atsisakyti. Priežasties nurodyti nereikia. Patvirtinimą iš karto gausite el. paštu.</p></div>
<form class="form nar" action="/send.php" method="post" data-ajax data-withdraw data-next="/atsisakyti-sutarties/gauta/">
<input type="hidden" name="form" value="atsisakymas"><input type="hidden" name="ts">
<div class="hp" aria-hidden="true"><label>Svetainė<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="w stack" data-step1>
<label>Vardas ir pavardė<input name="name" autocomplete="name" required maxlength="100"></label>
<label>Kuri sutartis ar užsakymas<input name="order" required maxlength="300" placeholder="Pvz., „Audi A6“ patikra, gruodžio 20 d."></label>
<label>El. paštas patvirtinimui<input name="email" type="email" autocomplete="email" required maxlength="150"></label>
<div><button class="btn" type="button" data-next-step hidden>Atsisakyti sutarties</button></div></div>
<div class="w stack" data-step2><h2 tabindex="-1">Patikrinkite ir patvirtinkite</h2>
<p>Pranešu, kad atsisakau sutarties.</p>
<dl class="rows"><div><dt>Vardas ir pavardė</dt><dd data-echo="name"></dd></div><div><dt>Sutartis</dt><dd data-echo="order"></dd></div><div><dt>El. paštas</dt><dd data-echo="email"></dd></div></dl>
<p role="status" hidden></p>
<div class="acts"><button class="btn" type="submit">Patvirtinti sutarties atsisakymą</button><button class="btn line" type="button" data-back>Grįžti ir pataisyti</button></div></div>
</form><p class="note nar">Atsisakyti galite ir el. paštu <a href="{MAIL}">{C['email']}</a>. Kada ir kiek pinigų grąžiname, surašyta <a href="/grazinimo-politika/">grąžinimo politikoje</a>.</p></div>""")
WITHDRAWN = dict(path="/atsisakyti-sutarties/gauta/", title="Sutarties atsisakymas gautas | Autoinspect", desc="Gavome jūsų pranešimą.", index=False,
                 body=f"""<div class="wrap"><div class="ph"><h1>Gavome jūsų pranešimą</h1><p class="lead">Patvirtinimą su data ir laiku išsiuntėme jūsų nurodytu el. paštu. Jei per kelias minutes jo nematote, patikrinkite šlamšto aplanką arba skambinkite <a href="{TEL}">{C['phone']}</a>.</p></div></div>""")
NOTFOUND = dict(path="/404.html", file="404.html", title="Puslapis nerastas | Autoinspect", desc="Tokio puslapio nėra.", index=False,
                body="""<div class="wrap"><div class="ph"><h1>Tokio puslapio nėra</h1><p class="lead">Gal adresas pasikeitė arba įsivėlė klaida.</p><div class="acts"><a class="btn" href="/">Į pradžią</a><a class="btn line" href="/paslaugos/">Paslaugos</a></div></div></div>""")


def legal(path, file, h1, title, desc):
    return dict(path=path, title=title, desc=desc, crumbs=[(h1, path)],
                body=f'<div class="wrap"><div class="ph"><h1>{h1}</h1><p class="note">Galioja nuo {C["updated"]}</p></div><div class="art legal">{(LEGAL / file).read_text()}</div></div>')


PAGES = [
    dict(path="/", file="index.html", title="Automobilio patikra prieš perkant visoje Lietuvoje | Autoinspect",
         desc="Patikriname naudotą automobilį prieš jums perkant: dažų storis, diagnostika, bandomasis važiavimas. PDF ataskaita su nuotraukomis. Nuo 150 € su PVM.",
         body=HOME, ld=[HOME_FAQ_LD]),
    SERVICES_PAGE, ONE, THREE, PICK, ABROAD, PRICES, CASES, GUIDE, CONTACT, THANKS,
    legal("/paslaugu-teikimo-salygos/", "salygos.html", "Paslaugų teikimo sąlygos", "Paslaugų teikimo sąlygos | Autoinspect", "Kaip užsakoma, apmokama ir atliekama automobilio patikra, ką apima ataskaita, už ką atsakome ir kaip sprendžiami ginčai."),
    legal("/grazinimo-politika/", "grazinimas.html", "Pinigų grąžinimo politika", "Pinigų grąžinimo politika | Autoinspect", "Kada grąžiname avansą, kaip atsisakyti sutarties per 14 dienų ir per kiek laiko pervedame pinigus."),
    legal("/privatumo-politika/", "privatumas.html", "Privatumo politika", "Privatumo politika | Autoinspect", "Kokius asmens duomenis tvarko MB Autoinspect, kam jų reikia, kiek laiko saugome ir kaip pasinaudoti savo teisėmis."),
    legal("/slapuku-politika/", "slapukai.html", "Slapukų politika", "Slapukų politika | Autoinspect", "Kokius slapukus naudoja autoinspect.lt, kiek jie galioja ir kaip pakeisti arba atšaukti sutikimą."),
    WITHDRAW, WITHDRAWN, NOTFOUND,
]
