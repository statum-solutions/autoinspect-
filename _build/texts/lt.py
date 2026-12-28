"""Lietuviški tekstai. Nuorodos visose kalbose rašomos lietuviškais adresais, build.py jas pakeičia."""
UI = dict(
    locale="lt_LT", name="Lietuvių", home="Pradžia", skip="Pereiti prie turinio", menu="Meniu", close="Uždaryti",
    main_nav="Pagrindinis meniu", lang="Kalba", order="Užsakyti patikrą", call="Skambinti", crumbs="Kelias",
    services="Paslaugos", prices="Kainos", guide="Patarimai", contact="Kontaktai",
    terms_h="Sąlygos", terms="Paslaugų teikimo sąlygos", refund="Pinigų grąžinimas", privacy="Privatumo politika",
    cookies="Slapukų politika", cookie_set="Slapukų nustatymai", withdraw="Atsisakyti sutarties čia",
    code="Įmonės kodas", vat="PVM kodas", vat_note="Kainos nurodytos su PVM.", model="3D automobilių modeliai", changed="pakeisti", marks="Automobilių ženklai priklauso jų savininkams, su gamintojais nesame susiję.",
    all_services="Visos paslaugos", valid="Galioja nuo", updated="2026 m. gruodžio 24 d.", updated_terms="2026 m. gruodžio 25 d.", info="Patikra yra informacinio pobūdžio.", more="Plačiau",
    country="Lietuva", questions="Klausimai", from_="nuo",
)
SERVICES = {
    "one": ("Vieno automobilio patikra", "150 €", "Turite nusižiūrėję konkretų automobilį. Nuvažiuojame, patikriname ir pasakome, ką radome ir ar rekomenduotume pirkti."),
    "three": ("Trijų automobilių patikra", "300 €", "Renkatės iš kelių variantų. Patikriname tris ir palyginame. Atskirai kainuotų 450 €."),
    "pick": ("Automobilio parinkimas", "500 €", "Pasakote biudžetą ir pageidavimus. Ieškome, tikriname ir deramės, kol randame tinkamą."),
    "abroad": ("Patikra užsienyje", "Sutartinė", "Automobilis Vokietijoje, Belgijoje ar kitur. Patikriname prieš jums sumokant."),
}
CHECKS = [
    ("Kėbulas ir dažai", "Matuojame dažų storį ant kiekvienos detalės, žiūrime tarpus, varžtus, suvirinimo siūles ir rūdis."),
    ("Variklis", "Klausome šalto ir įšilusio variklio, ieškome skysčių nuotėkių, tikriname diržus, dūmus ir vibraciją."),
    ("Pavarų dėžė", "Vertiname perjungimus, trūkčiojimą, sankabą, pusašius ir pavaros garsus."),
    ("Važiuoklė ir stabdžiai", "Apžiūrime amortizatorius, šarnyrus, padangas, stabdžių diskus ir kaladėles."),
    ("Elektronika", "Įjungiame viską, kas įsijungia: langus, žibintus, kameras, klimatą, multimediją."),
    ("Diagnostika", "Prisijungiame prie automobilio kompiuterio ir nuskaitome variklio, dėžės, ABS, oro pagalvių ir kitų blokų klaidas."),
    ("VIN ir komplektacija", "Sutikriname kėbulo numerį, metus, įrangą ir tai, kas parašyta skelbime."),
    ("Salonas", "Vertiname sėdynių, vairo ir pedalų nusidėvėjimą ir lyginame jį su rida."),
    ("Bandomasis važiavimas", "Tikriname, kaip automobilis traukia, stabdo, laiko kryptį ir ar kas nors beldžia."),
    ("Derybos", "Surastus trūkumus paverčiame argumentais ir kalbamės su pardavėju dėl kainos."),
]
CALC = dict(
    where3="Kur stovi visi trys", same="Viename mieste", diff="Skirtinguose miestuose", city1="Pirmo automobilio miestas", city2="Antro automobilio miestas", city3="Trečio automobilio miestas",
    h="Kiek kainuos jūsų patikra", h2="Suskaičiuokite savo kainą", service="Paslauga", city="Kur stovi automobilis",
    ph="Pasirinkite arba įrašykite miestą", open="Rodyti miestų sąrašą", start="Pasirinkite miestą ir pamatysite kainą su kelione.",
    go="Užsakyti už šią kainą", map="Lietuvos žemėlapis: pasirinkite miestą", form_h="Parašykite mums, atsakysime su kaina",
)
FORM = dict(
    phone="Telefonas", name="Vardas", service="Paslauga", unknown="Dar nežinau", link="Skelbimo nuoroda",
    link_ph="Autoplius, Autogidas, mobile.de", city="Miestas, kur stovi automobilis", email="El. paštas ataskaitai",
    msg="Ką dar turėtume žinoti", send="Siųsti užklausą", hp="Svetainė",
    note='Būtinas tik telefonas. Užklausa nieko nekainuoja ir neįpareigoja. Patikra yra informacinio pobūdžio, pirkti ar ne sprendžiate jūs: <a href="/paslaugu-teikimo-salygos/">paslaugų teikimo sąlygos</a>. Kaip saugome duomenis, rašome <a href="/privatumo-politika/">privatumo politikoje</a>.',
)
HOME = dict(
    title="Automobilio patikra prieš perkant visoje Lietuvoje | Autoinspect",
    desc="Patikriname naudotą automobilį prieš jums perkant: dažų storis, diagnostika, bandomasis važiavimas. PDF ataskaita su nuotraukomis. Nuo 150 € su PVM.",
    h1="Automobilio patikra prieš perkant",
    lead="Nuvažiuojame pas pardavėją, apžiūrime automobilį nuo dažų iki elektronikos ir paskambiname jums dar stovėdami šalia jo.",
    ring="Tikri skirtingų markių automobiliai ant platformų, didinamasis stiklas peršviečia vieną iš jų", car="Baltas automobilis iš šono tamsioje studijoje", xray="Tas pats automobilis peršviestas: matosi variklis, pavara ir stabdžiai",
    facts=[("map-trifold", "Visa Lietuva", "atvykstame pas pardavėją"), ("clock", "1–2 valandos", "trunka apžiūra"),
           ("phone-call", "Skambutis iš karto", "vos baigę apžiūrą"), ("file-pdf", "PDF ataskaita", "per 30 min.–3 val.")],
    scan_h="Ką matome mes, bet nematote skelbime", scan_p="Kiekviena patikra apima dešimt dalių. Pasirinkite dalį ir pamatysite, kur ji yra ir ką joje tikriname.",
    svc_h="Pasirinkite patikrą", hit="Dažniausiai užsakoma",
    price_h="Kaina jūsų mieste", price_p="Vilniuje ir 25 km aplink jį kelionė įskaičiuota. Toliau pridedame 50 € už kiekvieną pradėtą 100 km į vieną pusę.",
    rep_h="Ataskaita, kurią supras kiekvienas",
    rep_p="Patikrą pildome savo programėlėje tiesiai prie automobilio, todėl nuotraukos ir pastabos iš karto patenka į ataskaitą. Prie kiekvieno punkto matote aiškią būseną, o pabaigoje rasite mūsų rekomendaciją. Pirkti ar ne, sprendžiate jūs.",
    rep=[("images", "Nuotraukos ir vaizdo įrašai prie kiekvieno radinio"), ("list-checks", "Būsena prie kiekvienos patikrintos dalies"),
         ("wrench", "Orientacinės remonto kainos"), ("seal-check", "Inspektoriaus išvada ir rekomendacija")],
    ex_h="Taip atrodo ataskaita", ex_p="Pavyzdys pagal tikrą mūsų patikrą. Kliento, pardavėjo ir VIN duomenys pašalinti, tekstas sutrumpintas.", ex_b="Atidaryti pavyzdį PDF",
    ex_alt=['Automobilio duomenys, santrauka ir rekomendacija', 'Rasti defektai su nuotraukomis', 'Defekto nuotrauka su dažų storio matuokliu', 'Variklis, diagnostika, važiavimas ir salonas'],
    how_h="Kaip viskas vyksta",
    how=[("link", "Atsiunčiate skelbimą", "Užtenka nuorodos ir miesto. Patvirtiname kainą ir pasakome, kada galime važiuoti."),
         ("handshake", "Susitariame su pardavėju", "Skambiname jam patys. Kai laikas aiškus, sumokate avansą."),
         ("magnifying-glass", "Tikriname ir skambiname", "Apžiūra trunka 1–2 valandas. Po jos iš karto išgirstate, ką radome."),
         ("file-pdf", "Gaunate ataskaitą", "Atsiunčiame PDF ir sąskaitą. Jei tariatės dėl kainos, padedame derėtis.")],
    ig_h="Mūsų patikros „Instagram“", ig_p="Automobiliai, kuriuos apžiūrėjome, ir tai, ką juose radome.", ig_b="Atidaryti @auto_inspect_lt",
    form_h="Atsiųskite skelbimą", form_p="Atsakysime su kaina ir artimiausiu laiku. Skubate? Skambinkite.",
    faq_h="Klausimai prieš užsakant",
    faq=[("Ar man reikia dalyvauti patikroje?", "Nereikia. Su pardavėju susitariame patys, o po apžiūros paskambiname ir viską papasakojame. Jei norite atvažiuoti, prašom."),
         ("Kaip greitai gausiu ataskaitą?", "Paskambiname iškart po apžiūros. PDF ataskaita paprastai pasiekia jus per 30 minučių–3 valandas."),
         ("O jei automobilį parduos anksčiau, nei atvažiuosite?", "Avansas lieka jums. Atsiųskite kito automobilio skelbimą per 60 dienų ir įskaitysime jį į naują patikrą."),
         ("Ar tikrinate elektromobilius ir hibridus?", "Taip. Apžiūrime kėbulą, važiuoklę ir saloną, nuskaitome klaidas. Kiek duomenų apie bateriją pavyks gauti, priklauso nuo modelio, todėl atsiųskite skelbimą ir pasakysime iš anksto."),
         ("Ar galite garantuoti, kad automobilis nesuges?", "Tokios garantijos niekas sąžiningai duoti negali. Automobilio neardome, todėl vertiname tai, ką galima nustatyti apžiūra, matavimais, diagnostika ir važiuojant. Naudotas automobilis gali sugesti ir kitą savaitę, net jei patikros dieną viskas veikė. Mes suteikiame informaciją, kad sprendimą priimtumėte žinodami jo būklę."),
         ("Kada reikia mokėti?", "Suderinus apžiūrą sumokate avansą, vieno automobilio patikrai tai 50 €. Likutį pervedate gavę ataskaitą ir sąskaitą.")],
)
SVC_PAGES = {
    "one": dict(
        title="Vieno automobilio patikra prieš perkant, 150 € | Autoinspect",
        desc="Atvykstame pas pardavėją, patikriname kėbulą, variklį, elektroniką ir važiuojame. Skambutis iš karto, PDF ataskaita per 30 min.–3 val. Kaina 150 € su PVM.",
        lead="Radote automobilį ir norite žinoti, kokia tikroji jo būklė. Nuvažiuosime ir patikrinsime, jums patiems vykti nebūtina.",
        body=[("list-checks", "Kas įeina", "{checks}"),
              ("map-pin", "Ko reikia iš jūsų", "<p>Skelbimo nuorodos ir miesto. Jei jau kalbėjote su pardavėju, pasakykite, ką jis pažadėjo, ir patikrinsime būtent tai. Toliau skambiname, deriname laiką ir važiuojame mes.</p><p>Tikriname pas privatų pardavėją, turguje, aikštelėje ir salone. Kaina visur vienoda.</p>"),
              ("warning", "Kada patikra būna trumpesnė", "<p>Kartais pardavėjas neleidžia važiuoti arba prisijungti prie automobilio kompiuterio. Kartais automobilis purvinas ar jau sutemę. Tokiu atveju patikriname viską, ką galima, o likusias vietas ataskaitoje pažymime kaip nepatikrintas.</p>")],
        facts=[("Apžiūra", "1–2 val."), ("Ataskaita", "30 min.–3 val."), ("Avansas", "50 €"), ("Kelionė Vilniuje", "Įskaičiuota"), ("Toliau nei 25 km", "+50 € už 100 km")],
        faq=[("Ar kaina tokia pati prabangiam automobiliui?", "Taip, 150 € galioja visoms markėms. Papildomai gali kainuoti tik kelionė už Vilniaus."),
             ("Ar galite patikrinti šiandien?", "Priklauso nuo miesto ir nuo to, ar pardavėjas gali parodyti automobilį. Paskambinkite ir iš karto pasakysime artimiausią laiką."),
             ("Ar reikia pasirašyti sutartį?", "Vieno automobilio patikrai atskiros sutarties nereikia. Sąlygas ir kainą patvirtiname žinute arba el. paštu.")]),
    "three": dict(
        title="Trijų automobilių patikra ir palyginimas, 300 € | Autoinspect",
        desc="Patikriname tris jūsų pasirinktus automobilius ir palyginame, kuris geriausias. 300 € su PVM vietoj 450 €, trys PDF ataskaitos su nuotraukomis.",
        lead="Kai skelbimai panašūs, o kainos skiriasi keliais šimtais eurų, lengviausia spręsti pamačius tris ataskaitas šalia.",
        body=[("list-checks", "Kaip tai veikia", "<p>Atsiunčiate tris skelbimus iš karto arba po vieną. Kiekvieną automobilį tikriname visa apimtimi, kaip ir užsakius vieną patikrą: nuo dažų storio iki bandomojo važiavimo.</p><p>Gaunate tris atskiras ataskaitas ir vieną aiškų palyginimą: kurį verta pirkti, kurį tik nusiderėjus, o kurį geriau palikti kitam.</p>"),
              ("currency-eur", "Kodėl trys, o kaina kaip už du", "<p>Aplankyti kelis pardavėjus viena kelione pigiau ir mums. Todėl tris automobilius tikriname už 300 €, nors atskirai kainuotų 450 €.</p><p>Kelionę iki miesto skaičiuojame vieną kartą, o ne už kiekvieną automobilį. Jei visi trys Kaune, sumokate 300 € ir 50 € už kelionę. Važinėjimas pačiame mieste nieko nekainuoja.</p>"),
              ("seal-check", "Jei jau pirmas tinka", '<p>Taip nutinka. Pasakykite, kad likusių tikrinti nebereikia, ir sutarsime dėl pinigų pagal tai, kiek darbo jau atlikta. Tvarka surašyta <a href="/grazinimo-politika/">grąžinimo politikoje</a>.</p>')],
        facts=[("Trukmė", "1–2 dienos"), ("Avansas", "150 €"), ("Likutis", "150 € gavus ataskaitas"), ("Kelionė Vilniuje", "Įskaičiuota"), ("Toliau nei 25 km", "+50 € už 100 km")],
        faq=[("Ar automobiliai turi būti tame pačiame mieste?", "Nebūtinai, bet taip pigiau. Kai visi viename mieste, už kelionę mokate vieną kartą. Kai miestai skirtingi, pridedame kelionę iki kiekvieno iš jų. Bendrą kainą patvirtiname prieš pradėdami."),
             ("Ar galiu pakeisti vieną iš trijų automobilių?", "Taip, kol jo dar nepatikrinome. Atsiųskite kitą skelbimą."),
             ("Ar reikia rinktis visus tris iš karto?", "Ne. Galite pradėti nuo vieno, o kitus atsiųsti vėliau.")]),
    "pick": dict(
        title="Automobilio parinkimas pagal biudžetą, 500 € | Autoinspect",
        desc="Surandame automobilį pagal jūsų biudžetą ir pageidavimus, patikriname variantus ir deramės su pardavėju. Kaina 500 € su PVM, rašytinė sutartis.",
        lead="Neturite laiko naršyti skelbimų ir važinėti po aikšteles. Pasakote, ko reikia, o ieškome mes.",
        body=[("chat-circle-text", "Nuo ko pradedame", "<p>Susiskambiname ir išsiaiškiname, kam automobilis skirtas: miestui, šeimai, darbui ar ilgoms kelionėms. Užrašome biudžetą, kėbulą, variklį, pavarų dėžę, metus ir dalykus, dėl kurių nesiderėsite. Jei už tokią sumą gero varianto rinkoje nėra, pasakome iš karto.</p>"),
              ("list-magnifying-glass", "Ką darome toliau", "<p>Kasdien peržiūrime skelbimus, skambiname pardavėjams ir atmetame tuos, kurie neatsako į paprastus klausimus. Likusius aptariame su jumis. Pasirinktus tikriname visa apimtimi. Patikrų skaičius į kainą įskaičiuotas, papildomai apmokate tik kurą.</p><p>Radę tinkamą, atsiunčiame ataskaitą ir deramės su pardavėju. Galutinį sprendimą priimate jūs ir automobilį perkate tiesiogiai iš savininko.</p>"),
              ("file-text", "Sutartis", "<p>Prieš pradėdami pasirašome sutartį. Joje surašyti jūsų kriterijai, kaina, kuro apmokėjimas ir tai, kas vyksta, jei persigalvojate.</p>")],
        facts=[("Paieška", "Dažniausiai 1–4 savaitės"), ("Avansas", "250 €"), ("Kuras", "Atskirai"), ("Patikros", "Įskaičiuotos"), ("Sutartis", "Rašytinė")],
        faq=[("Koks biudžetas yra per mažas?", "Griežtos ribos nėra. Paskambinkite ir pasakysime, ko už jūsų sumą realu tikėtis."),
             ("Ar ieškote ir užsienyje?", "Pirmiausia Lietuvoje. Jei verta žiūrėti užsienyje, kelionę ir kainą suderiname atskirai."),
             ("Kas nutinka, jei automobilio nerandate?", "Peržiūrime kriterijus kartu su jumis ir ieškome toliau. Sutartį galite nutraukti bet kada ir sumokėti tik už atliktą darbą.")]),
    "abroad": dict(
        title="Automobilio patikra užsienyje prieš perkant | Autoinspect",
        desc="Patikriname automobilį Vokietijoje, Belgijoje, Nyderlanduose, Lenkijoje ir kitose šalyse, kol dar nesumokėjote. Kaina pagal šalį ir maršrutą, rašytinė sutartis.",
        lead="Pigesnis skelbimas Vokietijoje kartais brangiai kainuoja. Nuvykstame ir patikriname, kol pinigai dar pas jus.",
        body=[("globe-hemisphere-west", "Kada to verta", "<p>Kai perkate brangesnį ar retesnį automobilį, kai pardavėjas atsiunčia tik kelias nuotraukas arba prašo rezervacijos mokesčio. Prieš važiuodami patys paskambiname ir užduodame klausimus. Neretai to pakanka suprasti, kad vykti neverta.</p>"),
              ("currency-eur", "Kaip susidaro kaina", "<p>Ją sudaro patikra ir kelionės išlaidos: kuras arba lėktuvo bilietai, nakvynė, vietinis transportas. Sumą suskaičiuojame prieš kelionę ir surašome į sutartį. Bilietų neperkame, kol jų nepatvirtinate.</p>"),
              ("list-checks", "Apimtis tokia pati", "<p>Dažų storis, variklis, pavarų dėžė, važiuoklė, diagnostika, VIN, salonas ir bandomasis važiavimas. Po apžiūros paskambiname, o tą pačią dieną atsiunčiame ataskaitą su nuotraukomis ir vaizdo įrašais.</p>")],
        facts=[("Kaina", "Pagal šalį ir maršrutą"), ("Sutartis", "Rašytinė"), ("Kelionės išlaidos", "Suderinamos iš anksto")],
        faq=[("Į kurias šalis vykstate?", "Dažniausiai į ES šalis. Atsiųskite skelbimą ir pasakysime, ar galime ir kiek tai kainuotų."),
             ("Ar parvairuosite automobilį į Lietuvą?", "Tai atskiras susitarimas. Pasakykite apie tai iš karto, kad įtrauktume į maršrutą ir sutartį.")]),
}
SERVICES_PAGE = dict(
    title="Automobilių patikros paslaugos ir kainos | Autoinspect",
    desc="Vieno automobilio patikra 150 €, trijų 300 €, automobilio parinkimas 500 €, patikra užsienyje pagal susitarimą. Kainos su PVM, dirbame visoje Lietuvoje.",
    h1="Paslaugos", lead="Pasirinkite pagal tai, kiek jau nuspręsta: turite vieną automobilį, kelis variantus ar tik biudžetą.",
    checks_h="Kas įeina į kiekvieną patikrą",
)
PRICES = dict(
    title="Automobilio patikros kaina Vilniuje, Kaune, Klaipėdoje | Autoinspect",
    desc="Automobilio patikra Vilniuje 150 €, Kaune 200 €, Klaipėdoje 300 €. Skaičiuoklė visai Lietuvai, kainos su PVM ir kelione.",
    h1="Kiek kainuoja automobilio patikra",
    lead="Vieno automobilio patikra kainuoja 150 €, trijų 300 €. Prie jų prisideda kelionė, jei automobilis toliau nei 25 km nuo Vilniaus.",
    table_h="Kaina pagal miestą", cols=("Miestas", "Nuo Vilniaus", "Vienas automobilis", "Trys automobiliai"), here="Vietoje",
    note="Atstumai apytiksliai, keliais. Trijų automobilių kaina galioja, kai visi trys stovi tame pačiame mieste: kelionė skaičiuojama vieną kartą. Jei miestai skirtingi, pridedama kelionė iki kiekvieno iš jų. Galutinę kainą patvirtiname prieš užsakymą.",
    other_h="Kitos paslaugos", other=[("pick", "500 €, kuras atskirai"), ("abroad", "Pagal šalį ir maršrutą")], pay_h="Apie mokėjimą",
    faq=[("Kaip skaičiuojate kelionę?", "Vilniuje ir 25 km aplink jį kelionė įskaičiuota. Toliau pridedame 50 € už kiekvieną pradėtą 100 km į vieną pusę. Už grįžimą nemokate."),
         ("Ar kaina su PVM?", "Taip, visos svetainėje nurodytos kainos yra su PVM. Gausite sąskaitą faktūrą."),
         ("Ar kaina gali pasikeisti po patikros?", "Ne. Galutinę kainą patvirtiname prieš užsakymą. Papildomos išlaidos galimos tik jums sutikus.")],
)
GUIDE = dict(
    title="Kaip patikrinti automobilį prieš perkant: sąrašas | Autoinspect",
    desc="Ką pasižiūrėti pačiam prieš perkant naudotą automobilį: dokumentai, dažų storis, šaltas variklis, diagnostika, bandomasis važiavimas ir klausimai pardavėjui.",
    crumb="Kaip patikrinti automobilį", h1="Kaip patikrinti automobilį prieš perkant",
    lead="Dalį prastų variantų galite atmesti patys, per dvidešimt minučių ir be įrankių. Štai tvarka, kuria žiūrime mes.",
    parts=[("phone-call", "Dar nevažiuojant", "<p>Paprašykite VIN numerio. Jei pardavėjas jo neduoda, važiuoti neverta. Pagal VIN pasitikrinkite istoriją ir palyginkite ridą su ankstesniais įrašais. Lietuvoje registruoto automobilio pardavėjas turi turėti savininko deklaravimo kodą (SDK), jį galite paprašyti parodyti.</p><p>Paklauskite tiesiai: kas perdažyta, kada keistas tepalas, kodėl parduodate, ar galėsiu prisijungti prie automobilio kompiuterio. Atsakymus užsirašykite. Vietoje bus lengviau pastebėti, kas nesutampa.</p>"),
           ("paint-roller", "Kėbulas", "<p>Atsistokite prie automobilio kampo ir pažiūrėkite išilgai šono. Perdažyta detalė dažnai atspindi kitaip. Palyginkite tarpus tarp durų, sparnų ir dangčių kairėje ir dešinėje. Pažiūrėkite į variklio dangčio ir sparnų varžtus: nubraukti dažai rodo, kad detalė buvo nuimta.</p><p>Jei turite dažų storio matuoklį, palyginkite kelias detales tarpusavyje. Viena perdažyta detalė dar nėra bėda. Bėda, kai sluoksnis storas visur arba vienoje vietoje kelis kartus storesnis nei kitur, nes ten greičiausiai glaistas.</p>"),
           ("engine", "Variklis", "<p>Susitarkite, kad variklis būtų šaltas. Uždėkite ranką ant dangčio, kai atvažiuojate. Šiltas variklis slepia sunkų užvedimą, barškėjimą ir dūmus. Užvedę pasiklausykite pirmų sekundžių, atsukite tepalo dangtelį ir pažiūrėkite po automobiliu.</p>"),
           ("cpu", "Diagnostika", "<p>Pigus skaitytuvas parodys tik dalį klaidų. Svarbiausia atkreipti dėmesį, ar klaidos nebuvo ištrintos ką tik prieš jums atvykstant. Tai rodo neužbaigti savikontrolės testai ir trumpas nuvažiuotas atstumas nuo trynimo.</p>"),
           ("steering-wheel", "Važiavimas", "<p>Važiuokite bent penkiolika minučių: mieste, greičiau ir per nelygumus. Išjunkite muziką. Klausykite, ar nebeldžia, ir jauskite, ar stabdant automobilio netraukia į šoną. Automatinė dėžė turi perjungti be smūgių ir šalta, ir įšilusi.</p>"),
           ("seat", "Salonas ir rida", "<p>Nutrintas vairas, blizgantys pedalai ir įdubusi sėdynė su 120 000 km rida nedera. Įjunkite kiekvieną mygtuką: langus, šildymą, kamerą, kondicionierių. Smulkūs gedimai naujesniame automobilyje neretai kainuoja daugiau nei stabdžiai.</p>")],
    end_h="Kada kviesti mus", end="<p>Kada tik jums patogu. Vieni kviečia, nes nesupranta apie automobilius, kiti supranta, bet abejoja arba neturi laiko važiuoti. Galite užsakyti ir automobilio dar nematę: pamatėte skelbimą, atsiuntėte nuorodą, o pas pardavėją nuvažiuojame mes.</p><p>Po patikros paskambiname ir paaiškiname viską paprastai. Daug klientų tada iš karto apsisprendžia, net jei patys automobilio gyvai nematė.</p>",
)
CONTACT = dict(
    title="Kontaktai ir patikros užsakymas | Autoinspect",
    desc="Užsakykite automobilio patikrą: skambinkite {phone} arba atsiųskite skelbimo nuorodą. Dirbame visoje Lietuvoje. MB Autoinspect rekvizitai.",
    h1="Užsakyti patikrą", lead="Atsiųskite skelbimą, o mes atsakysime su kaina ir artimiausiu laiku. Skubate? Skambinkite.",
    rows=("Dirbame", "Visoje Lietuvoje", "Įmonė", "Įmonės kodas", "PVM kodas", "Buveinė"),
)
THANKS = dict(title="Užklausa išsiųsta | Autoinspect", h1="Gavome jūsų užklausą",
              lead="Peržiūrėsime skelbimą ir susisieksime nurodytu telefonu. Jei automobilį gali greitai nupirkti kiti, paskambinkite iš karto.")
WITHDRAW = dict(
    title="Atsisakyti sutarties čia | Autoinspect", crumb="Atsisakyti sutarties",
    desc="Sutarties atsisakymas internetu per 14 dienų. Patvirtinimą su data ir laiku iš karto atsiunčiame el. paštu.",
    h1="Atsisakyti sutarties čia", lead="Jei sutartį sudarėte nuotoliniu būdu, per 14 dienų galite jos atsisakyti. Priežasties nurodyti nereikia. Patvirtinimą iš karto gausite el. paštu.",
    name="Vardas ir pavardė", order="Kuri sutartis ar užsakymas", order_ph="Pvz., „Audi A6“ patikra, gruodžio 20 d.", email="El. paštas patvirtinimui",
    next="Atsisakyti sutarties", check="Patikrinkite ir patvirtinkite", say="Pranešu, kad atsisakau sutarties.", order_s="Sutartis", email_s="El. paštas",
    confirm="Patvirtinti sutarties atsisakymą", back="Grįžti ir pataisyti",
    note='Atsisakyti galite ir el. paštu <a href="{{mail}}">{{email}}</a>. Kada ir kiek pinigų grąžiname, surašyta <a href="/grazinimo-politika/">grąžinimo politikoje</a>.',
)
WITHDRAWN = dict(title="Sutarties atsisakymas gautas | Autoinspect", h1="Gavome jūsų pranešimą",
                 lead='Patvirtinimą su data ir laiku išsiuntėme jūsų nurodytu el. paštu. Jei per kelias minutes jo nematote, patikrinkite šlamšto aplanką arba skambinkite <a href="{{tel}}">{{phone}}</a>.')
NOTFOUND = dict(title="Puslapis nerastas | Autoinspect", h1="Tokio puslapio nėra", lead="Gal adresas pasikeitė arba įsivėlė klaida.", b="Į pradžią")
LEGAL = {
    "terms": ("Paslaugų teikimo sąlygos", "Kaip užsakoma, apmokama ir atliekama automobilio patikra, ką apima ataskaita, už ką atsakome ir kaip sprendžiami ginčai."),
    "refund": ("Pinigų grąžinimo politika", "Kada grąžiname avansą, kaip atsisakyti sutarties per 14 dienų ir per kiek laiko pervedame pinigus."),
    "privacy": ("Privatumo politika", "Kokius asmens duomenis tvarko MB Autoinspect, kam jų reikia, kiek laiko saugome ir kaip pasinaudoti savo teisėmis."),
    "cookies": ("Slapukų politika", "Kokius slapukus naudoja autoinspect.lt, kiek jie galioja ir kaip pakeisti arba atšaukti sutikimą."),
}
LEGAL_NOTE = ""
