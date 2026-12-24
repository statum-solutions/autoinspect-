<?php
// Užklausos ir sutarties atsisakymo formos.
$TO   = 'autoinspectteam@gmail.com';
$FROM = 'info@autoinspect.lt';   // siuntėjas turi būti savo domeno, kitaip laiškas nueina į šlamštą

header('X-Robots-Tag: noindex');
$json = strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
$kind = ($_POST['form'] ?? '') === 'atsisakymas' ? 'atsisakymas' : 'uzklausa';

function done($ok, $error = '') {
    global $json, $kind;
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        http_response_code($ok ? 200 : 422);
        echo json_encode(['ok' => $ok, 'error' => $error], JSON_UNESCAPED_UNICODE);
    } else {
        $page = $kind === 'uzklausa' ? '/kontaktai/' : '/atsisakyti-sutarties/';
        $next = $kind === 'uzklausa' ? '/aciu/' : '/atsisakyti-sutarties/gauta/';
        header('Location: ' . ($ok ? $next : $page . '?klaida=1#uzklausa'), true, 303);
    }
    exit;
}
function field($name, $max, $lines = false) {
    $v = $_POST[$name] ?? '';
    $v = is_string($v) ? trim($v) : '';
    $v = $lines ? str_replace(["\r", "\0"], '', $v) : preg_replace('/[\r\n\0]+/', ' ', $v);
    return mb_substr($v, 0, $max, 'UTF-8');
}
function send_mail($to, $subject, $body, $replyTo = '') {
    global $FROM;
    $h = "From: Autoinspect <$FROM>\r\n" . ($replyTo ? "Reply-To: $replyTo\r\n" : '')
       . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n";
    return @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', chunk_split(base64_encode($body)), $h, '-f' . $FROM);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: /', true, 303); exit; }
if (field('website', 50) !== '') done(true);               // robotų spąstai
$ts = (int) field('ts', 12);
$age = time() - $ts;                                      // kliento laikrodis gali skubėti, tada netikriname
if ($ts > 0 && $age >= 0 && $age < 2) done(false, 'Forma išsiųsta per greitai. Bandykite dar kartą.');

$name  = field('name', 100);
$email = field('email', 150);
date_default_timezone_set('Europe/Vilnius');
$now = date('Y-m-d H:i:s');

if ($kind === 'atsisakymas') {
    $order = field('order', 300);
    if ($name === '' || $order === '') done(false, 'Įrašykite vardą, pavardę ir užsakymą.');
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) done(false, 'Patikrinkite el. pašto adresą.');
    $text = "Pranešu, kad atsisakau sutarties.\n\nVardas, pavardė: $name\nUžsakymas: $order\nEl. paštas: $email\nPateikta: $now (Lietuvos laiku)\n";
    if (!send_mail($TO, 'Sutarties atsisakymas: ' . $name, $text, $email)) done(false, 'Išsiųsti nepavyko. Praneškite mums el. paštu ' . $TO . '.');
    send_mail($email, 'Gavome jūsų sutarties atsisakymą', "Patvirtiname, kad gavome jūsų pranešimą.\n\n$text\nJei priklauso grąžinti pinigus, grąžinsime ne vėliau kaip per 14 dienų nuo šio pranešimo gavimo.\n\nMB Autoinspect\n$TO\n", $TO);
    done(true);
}

$phone = field('phone', 40);
if (!preg_match('/^[0-9 +()\-]{6,40}$/', $phone)) done(false, 'Patikrinkite telefono numerį.');
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) done(false, 'Patikrinkite el. pašto adresą.');
$rows = [
    'Vardas' => $name, 'Telefonas' => $phone, 'El. paštas' => $email, 'Paslauga' => field('service', 100),
    'Automobilio vieta' => field('city', 100), 'Skelbimas' => field('link', 1000),
    'Žinutė' => field('message', 4000, true), 'Šaltinis' => field('source', 500), 'Laikas' => $now,
];
$body = "Nauja užklausa iš autoinspect.lt\n\n";
foreach ($rows as $k => $v) if ($v !== '') $body .= "$k: $v\n";
done(send_mail($TO, 'Nauja užklausa: ' . ($rows['Paslauga'] ?: 'patikra') . ($rows['Automobilio vieta'] ? ', ' . $rows['Automobilio vieta'] : ''), $body, $email), 'Išsiųsti nepavyko. Bandykite dar kartą arba parašykite el. paštu ' . $TO . '.');
