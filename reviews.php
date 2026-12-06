<?php
// Google reviews for the homepage, from the Google Places API (New).
// Config lives outside the repository, in reviews-config.php (one folder above public_html first,
// then next to this file; that copy is git-ignored). It returns an array:
//   <?php return ['key' => 'GOOGLE_PLACES_API_KEY', 'placeId' => 'ChIJ...'];
// The Places API returns at most 5 reviews per place. Showing more needs the Google Business Profile API.
// Responses are cached for 6 hours. Reviews are passed through as posted: no filtering or editing.
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: public, max-age=1800');

function out(array $data, int $code = 200): void { http_response_code($code); echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }

$cfg = null;
foreach ([dirname(__DIR__) . '/reviews-config.php', __DIR__ . '/reviews-config.php'] as $f) {
    if (is_file($f)) { $cfg = require $f; break; }
}
if (!is_array($cfg) || empty($cfg['key']) || empty($cfg['placeId'])) out(['reviews' => []]);

$cache = sys_get_temp_dir() . '/nt-reviews-' . md5($cfg['placeId']) . '.json';
if (is_file($cache) && time() - filemtime($cache) < 21600) { echo file_get_contents($cache); exit; }

$ch = curl_init('https://places.googleapis.com/v1/places/' . rawurlencode($cfg['placeId']));
curl_setopt_array($ch, [
    CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 8,
    CURLOPT_HTTPHEADER => ['X-Goog-Api-Key: ' . $cfg['key'], 'X-Goog-FieldMask: rating,userRatingCount,reviews,googleMapsUri'],
]);
$body = curl_exec($ch); $status = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
if ($body === false || $status !== 200) {
    if (is_file($cache)) { echo file_get_contents($cache); exit; }
    out(['reviews' => []]);
}
$p = json_decode($body, true) ?: [];
$reviews = [];
foreach ($p['reviews'] ?? [] as $r) {
    $reviews[] = [
        'name'   => $r['authorAttribution']['displayName'] ?? 'Google user',
        'photo'  => $r['authorAttribution']['photoUri'] ?? '',
        'author' => $r['authorAttribution']['uri'] ?? '',
        'rating' => (int)($r['rating'] ?? 0),
        'when'   => $r['relativePublishTimeDescription'] ?? '',
        'text'   => $r['originalText']['text'] ?? ($r['text']['text'] ?? ''),
    ];
}
$data = ['rating' => $p['rating'] ?? null, 'total' => $p['userRatingCount'] ?? 0, 'url' => $p['googleMapsUri'] ?? '', 'reviews' => $reviews];
$json = json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
@file_put_contents($cache, $json);
echo $json;
