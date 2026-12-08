<?php
// Footer "Stay in the loop" sign-up: emails the address to the same inbox as the contact form.
// Uses the contact form's config (one folder above public_html, or contact-config.php next to this file).
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
function done(bool $ok, string $msg): void { http_response_code($ok ? 200 : 400); echo json_encode(['ok' => $ok, 'message' => $msg]); exit; }
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') done(false, 'Use the form to subscribe.');
if (trim((string)($_POST['website'] ?? '')) !== '') done(true, "You're in. Watch your inbox.");
$email = mb_substr(trim(str_replace(["\r", "\n", "\0"], '', (string)($_POST['email'] ?? ''))), 0, 150);
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) done(false, 'Please enter a valid email address.');
$config = null;
foreach ([dirname(__DIR__) . '/nethertech-contact-config.php', __DIR__ . '/contact-config.php'] as $p) { if (is_file($p)) { $config = require $p; break; } }
if (!is_array($config) || !filter_var($config['to'] ?? '', FILTER_VALIDATE_EMAIL)) done(false, 'Sign-ups are being set up. Please try again later.');
$ip = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$bucket = sys_get_temp_dir() . '/nt-sub-' . hash('sha256', $ip);
$now = time();
$hits = array_filter(is_file($bucket) ? (array)json_decode((string)file_get_contents($bucket), true) : [], fn($t) => is_int($t) && $t > $now - 3600);
if (count($hits) >= 5) done(false, 'Too many tries. Please try again in an hour.');
$from = filter_var($config['from'] ?? '', FILTER_VALIDATE_EMAIL) ?: 'no-reply@netherteach.com';
$ok = mail($config['to'], 'NetherTech website: newsletter sign-up', "Newsletter sign-up: $email\n\nSent from the netherteach.com footer, " . gmdate('Y-m-d H:i') . " UTC", implode("\r\n", ['From: NetherTech Website <' . $from . '>', 'Reply-To: ' . $email, 'Content-Type: text/plain; charset=utf-8']));
if ($ok) { $hits[] = $now; @file_put_contents($bucket, json_encode(array_values($hits))); }
done($ok, $ok ? "You're in. Watch your inbox for updates." : 'Sorry, that did not work. Please try again.');
