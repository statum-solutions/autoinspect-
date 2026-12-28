"""English texts. Links use the Lithuanian paths, build.py rewrites them."""
UI = dict(
    locale="en_GB", name="English", home="Home", skip="Skip to content", menu="Menu", close="Close",
    main_nav="Main menu", lang="Language", order="Book an inspection", call="Call", crumbs="Breadcrumb",
    services="Services", prices="Prices", guide="Advice", contact="Contact",
    terms_h="Terms", terms="Terms of service", refund="Refunds", privacy="Privacy policy",
    cookies="Cookie policy", cookie_set="Cookie settings", withdraw="Withdraw from contract here",
    code="Company code", vat="VAT code", vat_note="Prices include VAT.", model="3D car models", changed="modified", marks="Car badges belong to their owners, we are not affiliated with the makers.",
    all_services="All services", valid="Valid from", updated="24 December 2026", updated_terms="25 December 2026", info="The inspection is informational.", more="Details",
    country="Lithuania", questions="Questions", from_="from",
)
SERVICES = {
    "one": ("Single car inspection", "150 €", "You have your eye on one car. We drive to it, inspect it and tell you what we found and whether we would recommend buying it."),
    "three": ("Three car inspection", "300 €", "You are choosing between several. We inspect three and compare them. Separately that would be 450 €."),
    "pick": ("Car sourcing", "500 €", "You give us a budget and a wish list. We search, inspect and negotiate until the right car turns up."),
    "abroad": ("Inspection abroad", "On request", "The car is in Germany, Belgium or elsewhere. We inspect it before you pay."),
}
CHECKS = [
    ("Body and paint", "We measure paint thickness on every panel and look at gaps, bolts, weld seams and rust."),
    ("Engine", "We listen to it cold and warm, look for leaks and check belts, smoke and vibration."),
    ("Gearbox", "We judge the shifts, jerks, clutch, driveshafts and drivetrain noise."),
    ("Suspension and brakes", "We look over the dampers, joints, tyres, brake discs and pads."),
    ("Electrics", "We switch on everything that switches on: windows, lights, cameras, climate, multimedia."),
    ("Diagnostics", "We plug into the car's computer and read faults from the engine, gearbox, ABS, airbags and other units."),
    ("VIN and equipment", "We match the VIN, year and equipment against what the advert says."),
    ("Interior", "We check wear on the seats, wheel and pedals and compare it with the mileage."),
    ("Test drive", "We check how the car pulls, brakes and tracks, and whether anything knocks."),
    ("Negotiation", "We turn the faults we found into arguments and talk to the seller about the price."),
]
CALC = dict(
    where3="Where are the three cars", same="In one town", diff="In different towns", city1="Town of the first car", city2="Town of the second car", city3="Town of the third car",
    h="What your inspection will cost", h2="Work out your price", service="Service", city="Where is the car",
    ph="Choose or type a town", open="Show the list of towns", start="Choose a town to see the price including travel.",
    go="Book at this price", map="Map of Lithuania: choose a town", form_h="Write to us and we will reply with a price",
)
FORM = dict(
    phone="Phone", name="Name", service="Service", unknown="Not sure yet", link="Link to the advert",
    link_ph="Autoplius, Autogidas, mobile.de", city="Town where the car is", email="Email for the report",
    msg="Anything else we should know", send="Send request", hp="Website",
    note='Only the phone number is required. A request is free and does not commit you to anything. The inspection is informational and the decision to buy is yours: <a href="/paslaugu-teikimo-salygos/">terms of service</a>. How we store data is explained in the <a href="/privatumo-politika/">privacy policy</a>.',
)
HOME = dict(
    title="Pre-purchase car inspection across Lithuania | Autoinspect",
    desc="We inspect a used car before you buy it: paint thickness, diagnostics, test drive. PDF report with photos. From 150 € including VAT, anywhere in Lithuania.",
    h1="Car inspection before you buy",
    lead="We drive to the seller, go over the car from paint to electronics and call you while we are still standing next to it.",
    ring="Real cars of different makes on platforms, the magnifier sees through one of them", car="White car from the side in a dark studio", xray="The same car seen through: engine, drivetrain and brakes are visible",
    facts=[("map-trifold", "All of Lithuania", "we go to the seller"), ("clock", "1–2 hours", "on the car"),
           ("phone-call", "A call right away", "as soon as we finish"), ("file-pdf", "PDF report", "in 30 min to 3 hours")],
    scan_h="What we see and the advert does not show", scan_p="Every inspection covers ten areas. Pick one to see where it is and what we check there.",
    svc_h="Choose your inspection", hit="Booked most often",
    price_h="The price in your town", price_p="Travel is included in Vilnius and within 25 km of it. Beyond that we add 50 € for every 100 km started, one way only.",
    rep_h="A report anyone can read",
    rep_p="We fill in the inspection in our own app right beside the car, so photos and notes go straight into the report. Every item has a clear status, and the last page gives our recommendation. The decision to buy is yours.",
    rep=[("images", "Photos and videos of every finding"), ("list-checks", "A status for every part we checked"),
         ("wrench", "Approximate repair costs"), ("seal-check", "The inspector's conclusion and advice")],
    ex_h="What the report looks like", ex_p="An example based on a real inspection of ours. Client, seller and VIN details are removed and the text is shortened.", ex_b="Open the example PDF",
    ex_alt=['Vehicle data, summary and recommendation', 'Defects found, with photos', 'Photo of a defect with a paint thickness gauge', 'Engine, diagnostics, test drive and interior'],
    how_h="How it goes",
    how=[("link", "You send the advert", "A link and the town are enough. We confirm the price and tell you when we can go."),
         ("handshake", "We arrange it with the seller", "We call them ourselves. Once the time is set, you pay the deposit."),
         ("magnifying-glass", "We inspect and call you", "It takes 1 to 2 hours. You hear what we found straight afterwards."),
         ("file-pdf", "You get the report", "We send the PDF and an invoice. If you are haggling, we help.")],
    ig_h="Our inspections on Instagram", ig_p="Cars we have looked at and what we found in them.", ig_b="Open @auto_inspect_lt",
    form_h="Send us the advert", form_p="We will reply with a price and the nearest free time. In a hurry? Call.",
    faq_h="Questions before booking",
    faq=[("Do I have to be there?", "No. We arrange it with the seller, then call you afterwards and explain everything. You are welcome to come if you like."),
         ("How soon will I get the report?", "We call right after the inspection. The PDF usually arrives within 30 minutes to 3 hours."),
         ("What if the car is sold before you get there?", "You keep the deposit. Send us another advert within 60 days and we will count it towards the new inspection."),
         ("Do you inspect electric cars and hybrids?", "Yes. We check the body, suspension and interior and read the faults. How much battery data we can get depends on the model, so send the advert and we will tell you in advance."),
         ("Can you guarantee the car will not break down?", "Nobody can honestly promise that. We do not take the car apart, so we judge what an inspection, measurements, diagnostics and a drive can show. A used car can break down a week later even if everything worked on the day of the inspection. We give you information so that you decide knowing its condition."),
         ("When do I pay?", "Once the inspection is arranged you pay a deposit, 50 € for a single car. You transfer the rest after receiving the report and the invoice.")],
)
SVC_PAGES = {
    "one": dict(
        title="Single car inspection before you buy, 150 € | Autoinspect",
        desc="We go to the seller, check the body, engine and electronics and take a test drive. A call right away, PDF report in 30 min to 3 hours. 150 € including VAT.",
        lead="You found a car and want to know its real condition. We will go and inspect it, and you do not have to be there.",
        body=[("list-checks", "What is included", "{checks}"),
              ("map-pin", "What we need from you", "<p>A link to the advert and the town. If you have already spoken to the seller, tell us what they promised and we will check exactly that. We do the calling, the scheduling and the driving.</p><p>We inspect at private sellers, car markets, used car lots and dealerships. The price is the same everywhere.</p>"),
              ("warning", "When an inspection is shorter", "<p>Sometimes the seller will not allow a test drive or a connection to the car's computer. Sometimes the car is dirty or it is already dark. Then we check everything we can and mark the rest in the report as not checked.</p>")],
        facts=[("Inspection", "1–2 hours"), ("Report", "30 min to 3 hours"), ("Deposit", "50 €"), ("Travel in Vilnius", "Included"), ("Beyond 25 km", "+50 € per 100 km")],
        faq=[("Is the price the same for a luxury car?", "Yes, 150 € for any make. The only possible extra is travel outside Vilnius."),
             ("Can you do it today?", "It depends on the town and on whether the seller can show the car. Call and we will tell you the nearest time straight away."),
             ("Do I have to sign a contract?", "No separate contract is needed for a single car. We confirm the terms and the price by message or email.")]),
    "three": dict(
        title="Three car inspection and comparison, 300 € | Autoinspect",
        desc="We inspect three cars of your choice and compare which is best. 300 € including VAT instead of 450 €, three PDF reports with photos.",
        lead="When the adverts look alike and the prices are a few hundred euros apart, three reports side by side make the choice easy.",
        body=[("list-checks", "How it works", "<p>Send three adverts at once or one at a time. Each car gets the full inspection, the same as when you book one: from paint thickness to the test drive.</p><p>You get three separate reports and one clear comparison: which car to buy, which one only at a discount, and which to leave for someone else.</p>"),
              ("currency-eur", "Why three for the price of two", "<p>Visiting several sellers in one trip is cheaper for us too. That is why three cars cost 300 €, although separately they would be 450 €.</p><p>We charge travel to a town once, not for each car. If all three are in Kaunas, you pay 300 € plus 50 € for travel. Driving around within the town costs nothing.</p>"),
              ("seal-check", "If the first one is right", '<p>It happens. Tell us the others are no longer needed and we will settle up for the work already done. The rules are in the <a href="/grazinimo-politika/">refund policy</a>.</p>')],
        facts=[("Duration", "1–2 days"), ("Deposit", "150 €"), ("Balance", "150 € after the reports"), ("Travel in Vilnius", "Included"), ("Beyond 25 km", "+50 € per 100 km")],
        faq=[("Do the cars have to be in the same town?", "Not necessarily, but it is cheaper. When all three are in one town, you pay for travel once. When the towns differ, we add travel to each of them. We confirm the total before we start."),
             ("Can I swap one of the three cars?", "Yes, as long as we have not inspected it yet. Send another advert."),
             ("Do I have to pick all three at once?", "No. Start with one and send the others later.")]),
    "pick": dict(
        title="Car sourcing within your budget, 500 € | Autoinspect",
        desc="We find a car to fit your budget and wishes, inspect the options and negotiate with the seller. 500 € including VAT, written contract.",
        lead="No time to scroll through adverts and drive around car lots? Tell us what you need and we will do the looking.",
        body=[("chat-circle-text", "Where we start", "<p>We talk on the phone and find out what the car is for: town, family, work or long trips. We write down the budget, body type, engine, gearbox, year and the things you will not compromise on. If the market has nothing decent for that money, we say so straight away.</p>"),
              ("list-magnifying-glass", "What we do next", "<p>We go through the adverts daily, call sellers and drop the ones who cannot answer simple questions. We discuss the rest with you. The cars you choose get the full inspection. All inspections are included in the price, you only pay for fuel on top.</p><p>When we find the right one, we send the report and negotiate with the seller. The final decision is yours and you buy the car directly from the owner.</p>"),
              ("file-text", "The contract", "<p>We sign a contract before starting. It sets out your criteria, the price, how fuel is paid for and what happens if you change your mind.</p>")],
        facts=[("Search", "Usually 1–4 weeks"), ("Deposit", "250 €"), ("Fuel", "Separate"), ("Inspections", "Included"), ("Contract", "Written")],
        faq=[("What budget is too small?", "There is no strict limit. Call and we will tell you what to expect for your money."),
             ("Do you search abroad too?", "Lithuania comes first. If it makes sense to look abroad, we agree the trip and the price separately."),
             ("What if you do not find a car?", "We go over the criteria with you and keep looking. You can end the contract at any time and pay only for the work done.")]),
    "abroad": dict(
        title="Car inspection abroad before you buy | Autoinspect",
        desc="We inspect cars in Germany, Belgium, the Netherlands, Poland and other countries before you pay. Price by country and route, written contract.",
        lead="A cheap advert in Germany can turn out expensive. We go and inspect the car while the money is still yours.",
        body=[("globe-hemisphere-west", "When it is worth it", "<p>When the car is expensive or rare, when the seller sends only a couple of photos or asks for a reservation fee. Before travelling we call and ask questions ourselves. Often that is enough to see the trip is not worth making.</p>"),
              ("currency-eur", "What the price is made of", "<p>The inspection plus travel: fuel or flights, accommodation, local transport. We work out the sum before the trip and put it in the contract. We do not buy tickets until you approve them.</p>"),
              ("list-checks", "The same scope", "<p>Paint thickness, engine, gearbox, suspension, diagnostics, VIN, interior and test drive. We call after the inspection and send the report with photos and videos the same day.</p>")],
        facts=[("Price", "By country and route"), ("Contract", "Written"), ("Travel costs", "Agreed in advance")],
        faq=[("Which countries do you travel to?", "Mostly EU countries. Send the advert and we will tell you whether we can go and what it would cost."),
             ("Will you bring the car to Lithuania?", "That is a separate arrangement. Mention it at the start so we can include it in the route and the contract.")]),
}
SERVICES_PAGE = dict(
    title="Car inspection services and prices | Autoinspect",
    desc="Single car inspection 150 €, three cars 300 €, car sourcing 500 €, inspection abroad on request. Prices include VAT, we work across Lithuania.",
    h1="Services", lead="Choose by how much is already decided: one car, a few options or just a budget.",
    checks_h="What every inspection includes",
)
PRICES = dict(
    title="Car inspection price in Vilnius, Kaunas, Klaipėda | Autoinspect",
    desc="Car inspection in Vilnius 150 €, in Kaunas 200 €, in Klaipėda 300 €. Calculator for all of Lithuania, prices include VAT and travel.",
    h1="How much a car inspection costs",
    lead="Inspecting one car costs 150 €, three cars 300 €. Travel is added if the car is more than 25 km from Vilnius.",
    table_h="Price by town", cols=("Town", "From Vilnius", "One car", "Three cars"), here="Local",
    note="Distances are approximate, by road. The three car price applies when all three are in the same town: travel is charged once. If the towns differ, travel to each of them is added. We confirm the final price before you book.",
    other_h="Other services", other=[("pick", "500 €, fuel separate"), ("abroad", "By country and route")], pay_h="About payment",
    faq=[("How do you calculate travel?", "Travel is included in Vilnius and within 25 km of it. Beyond that we add 50 € for every 100 km started, one way. You do not pay for the way back."),
         ("Does the price include VAT?", "Yes, all prices on this site include VAT. You will get an invoice."),
         ("Can the price change after the inspection?", "No. We confirm the final price before you book. Extra costs are possible only if you agree to them.")],
)
GUIDE = dict(
    title="How to check a used car before buying: a checklist | Autoinspect",
    desc="What to look at yourself before buying a used car: documents, paint, a cold engine, diagnostics, the test drive and questions for the seller.",
    crumb="How to check a used car", h1="How to check a used car before buying",
    lead="You can rule out some bad cars yourself in twenty minutes and without tools. This is the order we work in.",
    parts=[("phone-call", "Before you go", "<p>Ask for the VIN. If the seller will not give it, do not bother going. Use it to check the history and compare the mileage with earlier records. The seller of a car registered in Lithuania should have an owner declaration code (SDK), and you can ask to see it.</p><p>Ask directly: what has been repainted, when was the oil changed, why are you selling, may I plug into the car's computer. Write the answers down. It will be easier to spot what does not add up.</p>"),
           ("paint-roller", "Body", "<p>Stand at a corner of the car and look along its side. A repainted panel often reflects differently. Compare the gaps around doors, wings and lids on the left and right. Look at the bonnet and wing bolts: chipped paint means the panel has been off.</p><p>If you have a paint gauge, compare several panels with each other. One repainted panel is not a disaster. It is a problem when the layer is thick everywhere, or several times thicker in one spot than elsewhere, because there is probably filler underneath.</p>"),
           ("engine", "Engine", "<p>Agree that the engine will be cold. Put your hand on the bonnet when you arrive. A warm engine hides hard starting, rattles and smoke. Listen to the first few seconds after starting, open the oil cap and look under the car.</p>"),
           ("cpu", "Diagnostics", "<p>A cheap scanner shows only some of the faults. The important thing is whether the codes were cleared just before you came. Incomplete self-tests and a short distance since clearing give that away.</p>"),
           ("steering-wheel", "Test drive", "<p>Drive for at least fifteen minutes: in town, faster and over bumps. Turn the music off. Listen for knocks and notice whether the car pulls to one side under braking. An automatic should shift without thumps both cold and warm.</p>"),
           ("seat", "Interior and mileage", "<p>A worn wheel, shiny pedals and a sagging seat do not go with 120,000 km. Press every button: windows, heating, camera, air conditioning. Small faults on a newer car often cost more than brakes.</p>")],
    end_h="When to call us", end="<p>Whenever it suits you. Some people call because they know little about cars, others know cars but have doubts or no time to drive over. You can also book before seeing the car: you spot an advert, send us the link, and we go to the seller.</p><p>After the inspection we call and explain everything in plain words. Many clients decide right then, even without having seen the car themselves.</p>",
)
CONTACT = dict(
    title="Contact us and book a car inspection | Autoinspect",
    desc="Book a car inspection: call {phone} or send a link to the advert. We work across Lithuania. MB Autoinspect company details.",
    h1="Book an inspection", lead="Send us the advert and we will reply with a price and the nearest free time. In a hurry? Call.",
    rows=("We work", "Across Lithuania", "Company", "Company code", "VAT code", "Registered office"),
)
THANKS = dict(title="Request sent | Autoinspect", h1="We have your request",
              lead="We will look at the advert and contact you on the phone number you gave. If someone else might buy the car soon, call us now.")
WITHDRAW = dict(
    title="Withdraw from contract here | Autoinspect", crumb="Withdraw from contract",
    desc="Withdraw from a contract online within 14 days. You get an email confirmation with the date and time straight away.",
    h1="Withdraw from contract here", lead="If the contract was made at a distance, you can withdraw from it within 14 days. You do not have to give a reason. Confirmation comes by email straight away.",
    name="Full name", order="Which contract or order", order_ph="E.g. Audi A6 inspection, 20 December", email="Email for the confirmation",
    next="Withdraw from contract", check="Check and confirm", say="I hereby give notice that I withdraw from the contract.", order_s="Contract", email_s="Email",
    confirm="Confirm withdrawal", back="Go back and edit",
    note='You can also withdraw by email: <a href="{{mail}}">{{email}}</a>. When and how much we refund is set out in the <a href="/grazinimo-politika/">refund policy</a>.',
)
WITHDRAWN = dict(title="Withdrawal received | Autoinspect", h1="We have your notice",
                 lead='We have sent a confirmation with the date and time to the email you gave. If it does not arrive within a few minutes, check your spam folder or call <a href="{{tel}}">{{phone}}</a>.')
NOTFOUND = dict(title="Page not found | Autoinspect", h1="There is no such page", lead="The address may have changed or contain a typo.", b="Home page")
LEGAL = {
    "terms": ("Terms of service", "How a car inspection is ordered, paid for and carried out, what the report covers, what we are liable for and how disputes are resolved."),
    "refund": ("Refund policy", "When we refund the deposit, how to withdraw from the contract within 14 days and how soon we transfer the money."),
    "privacy": ("Privacy policy", "What personal data MB Autoinspect processes, why it is needed, how long we keep it and how to exercise your rights."),
    "cookies": ("Cookie policy", "Which cookies autoinspect.lt uses, how long they last and how to change or withdraw your consent."),
}
LEGAL_NOTE = "This is a translation. If versions differ, the Lithuanian one prevails. Your mandatory consumer rights apply in any case."
