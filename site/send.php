<?php
// Užklausos ir sutarties atsisakymo formos.
$TO   = 'autoinspectteam@gmail.com';
$FROM = 'info@autoinspect.lt';   // siuntėjas turi būti savo domeno, kitaip laiškas nueina į šlamštą

header('X-Robots-Tag: noindex');
$json = strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
$lang = in_array($_POST['lang'] ?? '', ['en', 'ru'], true) ? $_POST['lang'] : 'lt';
$kind = ($_POST['form'] ?? '') === 'atsisakymas' ? 'atsisakymas' : 'uzklausa';

// Klaidos ir puslapiai lankytojo kalba
const TEXT = [
    'lt' => ['fast' => 'Forma išsiųsta per greitai. Bandykite dar kartą.', 'who' => 'Įrašykite vardą, pavardę ir užsakymą.', 'email' => 'Patikrinkite el. pašto adresą.',
        'phone' => 'Patikrinkite telefono numerį.', 'fail' => 'Išsiųsti nepavyko. Bandykite dar kartą arba parašykite el. paštu %s.',
        'subject' => 'Gavome jūsų sutarties atsisakymą', 'say' => 'Pranešu, kad atsisakau sutarties.', 'name' => 'Vardas, pavardė', 'order' => 'Užsakymas', 'mail' => 'El. paštas', 'at' => 'Pateikta: %s (Lietuvos laiku)',
        'got' => 'Patvirtiname, kad gavome jūsų pranešimą.', 'money' => 'Jei priklauso grąžinti pinigus, grąžinsime ne vėliau kaip per 14 dienų nuo šio pranešimo gavimo.'],
    'en' => ['fast' => 'The form was sent too quickly. Please try again.', 'who' => 'Enter your full name and the order.', 'email' => 'Check the email address.',
        'phone' => 'Check the phone number.', 'fail' => 'Sending failed. Try again or write to %s.',
        'subject' => 'We received your withdrawal from the contract', 'say' => 'I hereby give notice that I withdraw from the contract.', 'name' => 'Full name', 'order' => 'Order', 'mail' => 'Email', 'at' => 'Submitted: %s (Lithuanian time)',
        'got' => 'We confirm that we have received your notice.', 'money' => 'If a refund is due, we will pay it no later than 14 days after receiving this notice.'],
    'ru' => ['fast' => 'Форма отправлена слишком быстро. Попробуйте ещё раз.', 'who' => 'Укажите имя, фамилию и заказ.', 'email' => 'Проверьте адрес эл. почты.',
        'phone' => 'Проверьте номер телефона.', 'fail' => 'Отправить не удалось. Попробуйте ещё раз или напишите на %s.',
        'subject' => 'Мы получили ваш отказ от договора', 'say' => 'Сообщаю, что отказываюсь от договора.', 'name' => 'Имя, фамилия', 'order' => 'Заказ', 'mail' => 'Эл. почта', 'at' => 'Подано: %s (время Литвы)',
        'got' => 'Подтверждаем, что получили ваше сообщение.', 'money' => 'Если деньги подлежат возврату, вернём их не позднее 14 дней после получения этого сообщения.'],
];
const PAGE = [
    'lt' => ['/kontaktai/', '/aciu/', '/atsisakyti-sutarties/', '/atsisakyti-sutarties/gauta/'],
    'en' => ['/en/contact/', '/en/aciu/', '/en/withdraw/', '/en/withdraw/received/'],
    'ru' => ['/ru/kontakty/', '/ru/aciu/', '/ru/otkaz-ot-dogovora/', '/ru/otkaz-ot-dogovora/polucheno/'],
];
function t($key) { global $lang, $TO; return sprintf(TEXT[$lang][$key], $TO); }

function done($ok, $error = '') {
    global $json, $kind, $lang;
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        http_response_code($ok ? 200 : 422);
        echo json_encode(['ok' => $ok, 'error' => $error], JSON_UNESCAPED_UNICODE);
    } else {
        [$page, $next] = array_slice(PAGE[$lang], $kind === 'uzklausa' ? 0 : 2, 2);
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
function e($s) { return htmlspecialchars($s, ENT_QUOTES, 'UTF-8'); }

/* Laiškas svetainės stiliumi. $rows: [ikona, pavadinimas, tekstas, nuoroda]; $buttons: [tekstas, nuoroda, raudonas?].
   Lentelės ir stiliai žymose, nes pašto programos kitaip nerodo. */
function letter($label, $title, $lead, $buttons, $rows, $foot) {
    $img = 'https://autoinspect.lt/img/mail/';
    $font = 'font-family:Arial,Helvetica,sans-serif;';
    $btn = $list = '';
    foreach ($buttons as [$text, $url, $red]) {
        $btn .= '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:10px"><tr><td align="center" bgcolor="' . ($red ? '#df101a' : '#070708') . '">'
            . '<a href="' . e($url) . '" style="display:block;padding:16px 12px;' . $font . 'font-size:17px;line-height:22px;font-weight:bold;color:#ffffff;text-decoration:none">' . e($text) . '</a></td></tr></table>';
    }
    foreach ($rows as [$icon, $name, $text, $url]) {
        $value = $url ? '<a href="' . e($url) . '" style="color:#070708;text-decoration:underline">' . e($text) . '</a>' : nl2br(e($text), false);
        $list .= '<tr><td width="40" valign="top" style="padding:14px 0;border-top:1px solid #dcdce0"><img src="' . $img . $icon . '.png" width="40" height="40" alt="" style="display:block;border:0"></td>'
            . '<td valign="middle" style="padding:14px 0 14px 14px;border-top:1px solid #dcdce0;' . $font . 'font-size:16px;line-height:23px;font-weight:bold;color:#070708;word-break:break-word">'
            . '<span style="font-size:13px;line-height:18px;font-weight:normal;color:#5c5c63">' . e($name) . '</span><br>' . $value . '</td></tr>';
    }
    return '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><title>' . e($label) . '</title></head>'
        . '<body style="margin:0;padding:0;background:#ececef"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ececef"><tr><td align="center" style="padding:20px 8px">'
        . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="max-width:600px;text-align:left">'
        . '<tr><td align="center" bgcolor="#070708" style="padding:22px 20px"><img src="' . $img . 'logo.png" width="300" alt="AUTOINSPECT.LT" style="display:block;border:0;width:100%;max-width:300px;height:auto;color:#ffffff;' . $font . 'font-size:24px;font-weight:bold"></td></tr>'
        . '<tr><td align="center" bgcolor="#df101a" style="padding:11px 20px;' . $font . 'font-size:16px;line-height:22px;font-weight:bold;color:#ffffff">' . e($label) . '</td></tr>'
        . '<tr><td style="padding:28px 24px 26px"><div style="' . $font . 'font-size:28px;line-height:34px;font-weight:bold;color:#070708;word-break:break-word">' . e($title) . '</div>'
        . ($lead !== '' ? '<div style="padding-top:6px;' . $font . 'font-size:17px;line-height:25px;color:#33333a">' . e($lead) . '</div>' : '')
        . ($btn ? '<div style="padding-top:10px">' . $btn . '</div>' : '') . '</td></tr>'
        . '<tr><td style="padding:0 24px 14px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">' . $list . '</table></td></tr>'
        . '<tr><td align="center" bgcolor="#070708" style="padding:18px 24px;' . $font . 'font-size:13px;line-height:20px;color:#c8c8cd">' . e($foot) . '</td></tr></table></td></tr></table></body></html>';
}
/* Tas pats laiškas dviem pavidalais: paprastu tekstu ir apipavidalintas */
function send_mail($to, $subject, $text, $html, $replyTo = '') {
    global $FROM;
    $mark = 'ai' . bin2hex(random_bytes(12));
    $body = '';
    foreach (['plain' => $text, 'html' => $html] as $type => $part) {
        $body .= "--$mark\r\nContent-Type: text/$type; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($part)) . "\r\n";
    }
    $h = "From: Autoinspect <$FROM>\r\n" . ($replyTo ? "Reply-To: $replyTo\r\n" : '')
       . "MIME-Version: 1.0\r\nContent-Type: multipart/alternative; boundary=\"$mark\"\r\n";
    return @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body . "--$mark--\r\n", $h, '-f' . $FROM);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: /', true, 303); exit; }
if (field('website', 50) !== '') done(true);               // robotų spąstai
$ts = (int) field('ts', 12);
$age = time() - $ts;                                      // kliento laikrodis gali skubėti, tada netikriname
if ($ts > 0 && $age >= 0 && $age < 2) done(false, t('fast'));

$name  = field('name', 100);
$email = field('email', 150);
date_default_timezone_set('Europe/Vilnius');
$now = date('Y-m-d H:i:s');

if ($kind === 'atsisakymas') {
    $order = field('order', 300);
    if ($name === '' || $order === '') done(false, t('who'));
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) done(false, t('email'));
    $text = t('say') . "\n\n" . t('name') . ": $name\n" . t('order') . ": $order\n" . t('mail') . ": $email\n" . sprintf(TEXT[$lang]['at'], $now) . "\n";
    $rows = [['file', t('order'), $order, ''], ['mail', t('mail'), $email, 'mailto:' . $email], ['time', trim(sprintf(TEXT[$lang]['at'], '')), $now, '']];
    $mine = letter('Sutarties atsisakymas', $name, t('say'), [['Atsakyti el. paštu', 'mailto:' . $email, true]], $rows, 'autoinspect.lt');
    $theirs = letter(t('subject'), t('got'), t('money'), [], array_merge([['message', $name, t('say'), '']], $rows), 'MB Autoinspect, ' . $TO);
    if (!send_mail($TO, 'Sutarties atsisakymas: ' . $name, $text, $mine, $email)) done(false, t('fail'));
    send_mail($email, t('subject'), t('got') . "\n\n$text\n" . t('money') . "\n\nMB Autoinspect\n$TO\n", $theirs, $TO);
    done(true);
}

$phone = field('phone', 40);
if (!preg_match('/^[0-9 +()\-]{6,40}$/', $phone)) done(false, t('phone'));
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) done(false, t('email'));
$service = field('service', 100);
$city    = field('city', 100);
$link    = field('link', 1000);
$msg     = field('message', 4000, true);
$source  = field('source', 500);
$speaks  = ['lt' => 'Lietuvių', 'en' => 'Anglų', 'ru' => 'Rusų'][$lang];

$tel = preg_replace('/[^0-9+]/', '', $phone);
$tel = preg_replace(['/^00/', '/^[80](?=6\d{7}$)/', '/^(?=370\d{8}$)/'], ['+', '+370', '+'], $tel);
// Adresas be tarpų tampa nuoroda; jei klientas įrašė tekstą, paliekamas tekstas
$url = preg_match('~^https?://\S+$~i', $link) ? $link : (preg_match('~^[a-z0-9-]+(\.[a-z0-9-]+)+(/\S*)?$~i', $link) ? 'https://' . $link : '');

$rows = [
    ['service', 'Paslauga', $service, ''],
    ['place', 'Automobilio vieta', $city, 'https://www.google.com/maps/search/?api=1&query=' . rawurlencode($city)],
    ['link', 'Skelbimas', $link, $url],
    ['message', 'Žinutė', $msg, ''],
    ['mail', 'El. paštas', $email, 'mailto:' . $email],
    ['lang', 'Kliento kalba', $speaks, ''],
    ['service', 'Iš kur atėjo', $source, ''],
    ['time', 'Gauta', $now, ''],
];
$rows = array_values(array_filter($rows, function ($r) { return $r[2] !== ''; }));
$buttons = [['Skambinti ' . $phone, 'tel:' . $tel, true]];
if ($url !== '') $buttons[] = ['Atidaryti skelbimą', $url, false];
if ($email !== '') $buttons[] = ['Atsakyti el. paštu', 'mailto:' . $email, false];

$text = "Nauja užklausa iš autoinspect.lt\n\n" . ($name !== '' ? "Vardas: $name\n" : '') . "Telefonas: $phone\n";
foreach ($rows as $r) $text .= "$r[1]: $r[2]\n";
$html = letter('Nauja užklausa iš svetainės', $name !== '' ? $name : 'Klientas vardo neįrašė', $phone, $buttons, $rows, 'Užklausa išsiųsta iš autoinspect.lt');
done(send_mail($TO, 'Nauja užklausa: ' . ($service ?: 'patikra') . ($city !== '' ? ', ' . $city : ''), $text, $html, $email), t('fail'));
