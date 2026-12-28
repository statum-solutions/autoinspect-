// Ataskaitos pavyzdys: PDF ir puslapių paveikslėliai trimis kalbomis. Paleisti: node _build/report/make.js
// Pagal tikrą ataskaitą; kliento, pardavėjo, vietos, skelbimo ir VIN duomenų čia nėra ir būti neturi.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const HERE = __dirname, SITE = path.join(HERE, '../../site');
const uri = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64');
const font = (n, r) => `@font-face{font-family:O;src:url(${uri(`${SITE}/fonts/onest-${n}.woff2`, 'font/woff2')});font-weight:100 900;unicode-range:${r}}`;
const img = n => uri(`${HERE}/${n}.jpg`, 'image/jpeg');

const T = {
  lt: {
    sub: 'Nepriklausoma automobilio patikra', h: 'Automobilio apžiūros ataskaita', date: 'Patikros data: 2026 m. lapkritis', page: 'Puslapis', ex: 'Pavyzdys',
    car: 'Automobilio duomenys', rows: [['Markė / Modelis', 'BMW M4'], ['Metai', '2018'], ['Kuras', 'Benzinas'], ['Variklis', '3.0'], ['Pavarų dėžė', 'Automatinė'], ['Pavara', 'Galiniai ratai'], ['Kėbulas', 'Kupė'], ['VIN', 'pavyzdyje paslėpta']],
    sum: 'Trumpa santrauka', n: ['Patikrinta punktų', 'Be defektų', 'Maži defektai', 'Rimti defektai', 'Reikia remonto', 'Nepavyko patikrinti'],
    rec: 'Galutinė inspektoriaus rekomendacija', verdict: 'Rasti rimti defektai. Pirkti nerekomenduojama be remonto.', main: 'Pagrindiniai rasti defektai',
    st: 'Būsena', mk: 'Pažymėta', ok: 'Viskas tvarkoje', minor: 'Nedidelis defektas', att: 'Reikalingas kliento dėmesys', bad: 'Rimtas defektas',
    body: 'Kėbulas ir pakaba', eng: 'Variklis ir pavarų dėžė', el: 'Elektronika ir diagnostika', drive: 'Bandomasis važiavimas', docs: 'Dokumentai', cabin: 'Salonas',
    b: [['2. Variklio dangtis', 'Perdažytas, yra storas dažų sluoksnis'], ['4. Kairysis priekinis sparnas', 'Perdažyta'], ['7. Kairysis galinis sparnas / galinis ketvirtis', 'Storas sluoksnis, glaistas, kėbulo remonto žymės'], ['13. Dešinysis priekinis sparnas', 'Storas sluoksnis, glaistas'], ['39. Durų angos / rėmai', 'Yra remonto žymių'], ['17. Kėbulo tarpai', 'Tarpai lygūs, yra nedidelių nuokrypių'], ['23. Padangos', 'Geros būklės, senos']],
    e: [['26. Variklis (vizualiai)', 'Vizualiai sausas'], ['27. Variklio užvedimas', 'Užsiveda gerai'], ['31. Aušinimo sistema'], ['34. Išmetimas ir dūmai']],
    d: [['3. Variklio klaidos', 'Klaidų nėra'], ['4. Pavarų dėžės klaidos', 'Klaidų nėra'], ['5. ABS / ESP / stabdžių sistemos klaidos', 'Klaidų nėra'], ['6. Oro pagalvių / SRS klaidos', 'Klaidų nėra'], ['4. Rida pagal blokus', 'Ridų nesutapimų nerasta']],
    v: [['28. Pavarų dėžė važiuojant', 'Veikia sklandžiai'], ['30. Pakaba važiuojant', 'Be aiškių pastabų'], ['31. Stabdžiai važiuojant', 'Veikia normaliai']],
    k: [['25. Dokumentų patikra', 'Dokumentai atitinka automobilį']], c: [['1. Bendra salono ir sėdynių būklė', 'Geros būklės, normalus dėvėjimasis pagal ridą'], ['11. Vairas, pedalai, pavarų svirtis', 'Būklė atitinka ridą']],
    law: 'Teisinė pastaba', lawt: 'Ši ataskaita atspindi automobilio būklę tik apžiūros metu. Ataskaita yra tik informacinė, sprendimą pirkti priima klientas.',
  },
  en: {
    sub: 'Independent vehicle inspection', h: 'Vehicle Inspection Report', date: 'Inspection date: November 2026', page: 'Page', ex: 'Example',
    car: 'Vehicle data', rows: [['Make / Model', 'BMW M4'], ['Year', '2018'], ['Fuel', 'Petrol'], ['Engine', '3.0'], ['Transmission', 'Automatic'], ['Drivetrain', 'RWD'], ['Body type', 'Coupe'], ['VIN', 'hidden in this example']],
    sum: 'Brief summary', n: ['Items inspected', 'No defects', 'Minor defects', 'Major defects', 'Repairs required', 'Could not be inspected'],
    rec: 'Final inspector recommendation', verdict: 'Major defects found. Not recommended for purchase without repair.', main: 'Main defects found',
    st: 'Status', mk: 'Marked', ok: 'All OK', minor: 'Minor defect', att: 'Requires client attention', bad: 'Major defect',
    body: 'Body and suspension', eng: 'Engine and transmission', el: 'Electronics and diagnostics', drive: 'Test drive', docs: 'Documents', cabin: 'Interior',
    b: [['2. Hood', 'Repainted, thick paint layer'], ['4. Left front fender', 'Repainted'], ['7. Left rear fender / rear quarter', 'Thick layer, filler (putty), signs of body repair'], ['13. Right front fender', 'Thick layer, filler (putty)'], ['39. Door openings / frames', 'Signs of repair'], ['17. Panel gaps', 'Gaps even, slight deviations'], ['23. Tyres', 'Good condition, old']],
    e: [['26. Engine (visual)', 'Visually dry'], ['27. Engine start', 'Starts well'], ['31. Cooling system'], ['34. Exhaust and smoke']],
    d: [['3. Engine faults', 'No faults'], ['4. Transmission faults', 'No faults'], ['5. ABS / ESP / brake system faults', 'No faults'], ['6. Airbag / SRS faults', 'No faults'], ['4. Mileage by control unit', 'No mileage mismatch found']],
    v: [['28. Transmission while driving', 'Works smoothly'], ['30. Suspension while driving', 'No clear remarks'], ['31. Brakes while driving', 'Work normally']],
    k: [['25. Document check', 'Documents match the car']], c: [['1. General interior and seat condition', 'Good condition, normal wear for the mileage'], ['11. Steering wheel, pedals, gear lever', 'Condition matches the mileage']],
    law: 'Legal notice', lawt: 'This report reflects the condition of the car only at the time of the inspection. It is informational, and the decision to buy is made by the client.',
  },
  ru: {
    sub: 'Независимая проверка автомобиля', h: 'Отчёт об осмотре автомобиля', date: 'Дата проверки: ноябрь 2026 г.', page: 'Страница', ex: 'Пример',
    car: 'Данные автомобиля', rows: [['Марка / Модель', 'BMW M4'], ['Год', '2018'], ['Топливо', 'Бензин'], ['Двигатель', '3.0'], ['КПП', 'Автомат'], ['Привод', 'Задний'], ['Кузов', 'Купе'], ['VIN', 'в примере скрыт']],
    sum: 'Краткое резюме', n: ['Пунктов проверено', 'Без дефектов', 'Незначительных дефектов', 'Серьёзных дефектов', 'Требуют ремонта', 'Не удалось проверить'],
    rec: 'Итоговая рекомендация инспектора', verdict: 'Найдены серьёзные дефекты. Без ремонта покупать не рекомендуем.', main: 'Основные найденные дефекты',
    st: 'Статус', mk: 'Отмечено', ok: 'Всё в порядке', minor: 'Незначительный дефект', att: 'Требует внимания клиента', bad: 'Серьёзный дефект',
    body: 'Кузов и подвеска', eng: 'Двигатель и коробка передач', el: 'Электроника и диагностика', drive: 'Тест-драйв', docs: 'Документы', cabin: 'Салон',
    b: [['2. Капот', 'Перекрашен, толстый слой краски'], ['4. Левое переднее крыло', 'Перекрашено'], ['7. Левое заднее крыло', 'Толстый слой, шпаклёвка, следы кузовного ремонта'], ['13. Правое переднее крыло', 'Толстый слой, шпаклёвка'], ['39. Дверные проёмы / рамки', 'Есть следы ремонта'], ['17. Зазоры кузова', 'Зазоры ровные, есть небольшие отклонения'], ['23. Шины', 'В хорошем состоянии, старые']],
    e: [['26. Двигатель визуально', 'Визуально сухой'], ['27. Запуск двигателя', 'Запускается хорошо'], ['31. Охлаждающая система'], ['34. Выхлоп и дымность']],
    d: [['3. Ошибки двигателя', 'Ошибок нет'], ['4. Ошибки коробки передач', 'Ошибок нет'], ['5. Ошибки ABS / ESP / тормозной системы', 'Ошибок нет'], ['6. Ошибки Airbag / SRS', 'Ошибок нет'], ['4. Пробег по блокам', 'Расхождений пробега не найдено']],
    v: [['28. Коробка передач в движении', 'Работает плавно'], ['30. Подвеска в движении', 'Без явных замечаний'], ['31. Тормоза в движении', 'Работают нормально']],
    k: [['25. Проверка документов', 'Документы соответствуют автомобилю']], c: [['1. Общее состояние салона и сидений', 'Хорошее состояние, нормальный износ для пробега'], ['11. Руль, педали, рычаг КПП', 'Состояние соответствует пробегу']],
    law: 'Правовая оговорка', lawt: 'Этот отчёт отражает состояние автомобиля только на момент осмотра. Отчёт носит информационный характер, решение о покупке принимает клиент.',
  },
};
const B = [['ok'], ['ok', 'minor'], ['bad', 'att'], ['att'], ['ok', 'att'], ['att'], ['ok', 'att']], PH = ['hood', 'fender', 'quarter', 'right', 'frame', 'gap', 'tyre'];

function doc(t) {
  const tone = s => s.includes('bad') ? 'r' : s.includes('minor') || s.includes('att') ? 'a' : 'g';
  const item = ([n, m], s = ['ok'], ph) => `<div class="it">${ph ? `<img src="${img(ph)}">` : ''}<div><b>${n}</b><p class="${tone(s)}">${t.st}: ${s.map(x => t[x]).join(', ')}</p>${m ? `<p>${t.mk}: ${m}</p>` : ''}</div></div>`;
  const list = (h, a) => `<h2>${h}</h2>${a.map(x => item(x)).join('')}`;
  const table = (r) => `<dl>${r.map(([a, b]) => `<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl>`;
  const pages = [
    `<header><img src="${uri(SITE + '/img/logo.png', 'image/png')}"><h1>AutoInspect LT</h1><p>${t.sub}</p><h1 class="s">${t.h}</h1><p class="m">BMW M4 2018</p><p>${t.date}</p></header>
     <h2>${t.car}</h2>${table(t.rows)}<h2>${t.sum}</h2>${table(t.n.map((n, i) => [n, [68, 56, 3, 1, 0, 0][i]]))}<h2>${t.rec}</h2><p class="r v">${t.verdict}</p>`,
    `<h2>${t.main}</h2>${item(t.b[2], B[2])}<h2>${t.body}</h2>${t.b.map((x, i) => item(x, B[i], PH[i])).join('')}`,
    `<div class="full">${item(t.b[2], B[2])}<img src="${img('quarter')}"></div>`,
    `<div class="two"><div>${list(t.eng, t.e)}${list(t.drive, t.v)}</div><div>${list(t.el, t.d)}${list(t.docs, t.k)}</div></div>
     <h2>${t.cabin}</h2>${item(t.c[0], ['ok'], 'seat')}${item(t.c[1], ['ok'], 'wheel')}<h2>${t.law}</h2><p>${t.lawt}</p>`,
  ];
  return `<!DOCTYPE html><html><head><meta charset="utf-8"><title>AutoInspect LT: ${t.h}</title><style>
${font('latin', 'U+0-FF,U+2000-206F,U+20AC')}${font('latin-ext', 'U+100-2BA')}${font('cyrillic', 'U+400-45F,U+2116')}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font:14px/1.45 O;color:#0a0a0b;-webkit-print-color-adjust:exact}
.p{width:794px;height:1122px;padding:48px 54px 64px;position:relative;overflow:hidden;background:#fff;break-after:page}.p:last-child{break-after:auto}
header{text-align:center;margin-bottom:6px;color:#55555c}header img{width:128px;display:block;margin:0 auto}h1{font-size:28px;line-height:1.2;color:#0a0a0b;font-weight:650}h1.s{font-size:23px;margin-top:18px}.m{font-size:18px;font-weight:600;margin:4px 0}
h2{font-size:21px;font-weight:650;padding-bottom:7px;margin:24px 0 10px;border-bottom:2px solid #df121c}.p>h2:first-child,.two h2:first-child{margin-top:0}
dl{display:grid;grid-template-columns:224px 1fr;gap:5px 0;font-size:15px}dt{color:#55555c}dd{font-weight:500}
.it{display:flex;gap:18px;align-items:center;padding:6px 0;color:#55555c}.it b{font-size:15.5px;color:#0a0a0b;font-weight:650}.it img{width:82px;height:100px;object-fit:cover;flex:none}
.g{color:#157a3a}.a{color:#a35200}.r{color:#d10f19}.g,.a,.r{font-weight:600}.v{font-size:18px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:36px}.two+h2{margin-top:20px}
.p:last-child .it{padding:3px 0}.p:last-child h2{margin-top:16px}
.full{display:flex;flex-direction:column;gap:14px;height:100%}.full>img{flex:1;min-height:0;width:100%;object-fit:cover}
.f{position:absolute;left:54px;right:54px;bottom:26px;display:flex;justify-content:space-between;font-size:12px;color:#6b6b72}
</style></head><body>${pages.map((x, i) => `<div class="p">${x}<div class="f"><span>AutoInspect LT</span><span>${t.ex}</span><span>${t.page} ${i + 1}</span></div></div>`).join('')}</body></html>`;
}

(async () => {
  const b = await chromium.launch();
  await Promise.all(Object.keys(T).map(async l => {
    const p = await b.newPage({ viewport: { width: 794, height: 1122 }, deviceScaleFactor: 1.2 });
    await p.setContent(doc(T[l])); await p.evaluate(() => document.fonts.ready);
    const over = await p.$$eval('.p', a => a.map(x => x.scrollHeight - x.clientHeight + '/' + Math.round(x.querySelector('.f').getBoundingClientRect().top - Math.max(...[...x.children].slice(0, -1).map(c => c.getBoundingClientRect().bottom)))));
    console.log(l, over.join(' '));
    await p.pdf({ path: `${SITE}/pavyzdys/ataskaita-${l}.pdf`, preferCSSPageSize: true, printBackground: true });
    const el = await p.$$('.p');
    for (let i = 0; i < el.length; i++) { const f = `/tmp/rep-${l}-${i + 1}.png`; await el[i].screenshot({ path: f }); execFileSync('python3', ['-c', `from PIL import Image;Image.open("${f}").convert("RGB").save("${SITE}/img/report/${l}-${i + 1}.webp",quality=80,method=6)`]); }
  }));
  await b.close();
})();
