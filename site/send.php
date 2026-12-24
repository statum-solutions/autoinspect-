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
    if (!send_mail($TO, 'Sutarties atsisakymas: ' . $name, $text, $email)) done(false, t('fail'));
    send_mail($email, t('subject'), t('got') . "\n\n$text\n" . t('money') . "\n\nMB Autoinspect\n$TO\n", $TO);
    done(true);
}

$phone = field('phone', 40);
if (!preg_match('/^[0-9 +()\-]{6,40}$/', $phone)) done(false, t('phone'));
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) done(false, t('email'));
$rows = [
    'Vardas' => $name, 'Telefonas' => $phone, 'El. paštas' => $email, 'Paslauga' => field('service', 100),
    'Automobilio vieta' => field('city', 100), 'Skelbimas' => field('link', 1000),
    'Žinutė' => field('message', 4000, true), 'Kalba' => ['lt' => 'lietuvių', 'en' => 'anglų', 'ru' => 'rusų'][$lang], 'Šaltinis' => field('source', 500), 'Laikas' => $now,
];
$body = "Nauja užklausa iš autoinspect.lt\n\n";
foreach ($rows as $k => $v) if ($v !== '') $body .= "$k: $v\n";
done(send_mail($TO, 'Nauja užklausa: ' . ($rows['Paslauga'] ?: 'patikra') . ($rows['Automobilio vieta'] ? ', ' . $rows['Automobilio vieta'] : ''), $body, $email), t('fail'));
