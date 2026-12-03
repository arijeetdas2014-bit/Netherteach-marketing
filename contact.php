<?php
// NetherTech contact form handler (Hostinger PHP).
// The recipient address lives outside the repository, in a config file that returns an array:
//   <?php return ['to' => 'sales@example.com', 'from' => 'no-reply@netherteach.com'];
// Looked up one folder above public_html first, then next to this file (that copy is git-ignored).
declare(strict_types=1);

$wantsJson = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');

function finish(bool $ok, string $error = ''): void {
    global $wantsJson;
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        http_response_code($ok ? 200 : 400);
        echo json_encode($ok ? ['ok' => true] : ['ok' => false, 'error' => $error]);
    } else {
        header('Location: /contact?sent=' . ($ok ? '1' : '0') . '#main', true, 303);
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: /contact', true, 303);
    exit;
}

// Spam trap: real people never fill the hidden "website" field.
if (trim((string)($_POST['website'] ?? '')) !== '') {
    finish(true);
}

$config = null;
foreach ([dirname(__DIR__) . '/nethertech-contact-config.php', __DIR__ . '/contact-config.php'] as $path) {
    if (is_file($path)) { $config = require $path; break; }
}
if (!is_array($config) || !filter_var($config['to'] ?? '', FILTER_VALIDATE_EMAIL)) {
    error_log('NetherTech contact form: recipient is not configured.');
    finish(false, 'Our contact form is being set up. Please try again later.');
}

// Simple rate limit: 5 messages per IP per hour.
$ip = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$bucket = sys_get_temp_dir() . '/nt-contact-' . hash('sha256', $ip);
$now = time();
$hits = array_filter(is_file($bucket) ? (array)json_decode((string)file_get_contents($bucket), true) : [], fn($t) => is_int($t) && $t > $now - 3600);
if (count($hits) >= 5) {
    finish(false, 'You have sent several messages already. Please try again in an hour.');
}

$clean = fn(string $k, int $max) => mb_substr(trim(str_replace(["\r", "\0"], '', (string)($_POST[$k] ?? ''))), 0, $max);
$name = $clean('name', 100);
$email = $clean('email', 150);
$company = $clean('company', 150);
$phone = $clean('phone', 30);
$size = $clean('team_size', 30);
$topic = $clean('topic', 40);
$message = $clean('message', 3000);

if ($name === '' || $message === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || preg_match('/[\n]/', $name . $email)) {
    finish(false, 'Please add your name, a valid work email and a message.');
}

$subject = 'NetherTech website: ' . ($topic !== '' ? $topic : 'New message') . ' from ' . $name;
$body = "Name: $name\nEmail: $email\nCompany: $company\nPhone: $phone\nTeam size: $size\nTopic: $topic\n\n$message\n\n--\nSent from the netherteach.com contact form, " . gmdate('Y-m-d H:i') . " UTC";
$from = filter_var($config['from'] ?? '', FILTER_VALIDATE_EMAIL) ?: 'no-reply@netherteach.com';
$headers = implode("\r\n", [
    'From: NetherTech Website <' . $from . '>',
    'Reply-To: ' . $email,
    'Content-Type: text/plain; charset=utf-8',
]);

$sent = mail($config['to'], '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers);
if ($sent) {
    $hits[] = $now;
    @file_put_contents($bucket, json_encode(array_values($hits)));
}
finish($sent, 'Sorry, your message could not be sent. Please try again.');
