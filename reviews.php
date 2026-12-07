<?php
// Google reviews for the homepage, from the Google Places API (New).
// Config lives outside the repository, in reviews-config.php (one folder above public_html first,
// then next to this file; that copy is git-ignored). It returns an array:
//   <?php return ['key' => 'GOOGLE_PLACES_API_KEY'];   // placeId is optional: it is looked up once from the name and location below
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
if (!is_array($cfg) || empty($cfg['key'])) out(['reviews' => []]);

// BeeQ Media Labs, New Town, Kolkata (the profile behind netherteach.com). Used to look up the
// Place ID once when reviews-config.php gives only the key. Maps link: ...!1s0x3a020ba4962cb09d:0x6f69cea4c778cb2b
const NT_PLACE_NAME = 'BeeQ Media Labs';
const NT_PLACE_CID  = '8028175017881160491';
const NT_PLACE_LAT  = 22.5705914;
const NT_PLACE_LNG  = 88.5106904;

if (empty($cfg['placeId'])) {
    $idCache = sys_get_temp_dir() . '/nt-reviews-placeid.txt';
    if (is_file($idCache) && time() - filemtime($idCache) < 2592000) {
        $cfg['placeId'] = trim((string)file_get_contents($idCache));
    } else {
        $ch = curl_init('https://places.googleapis.com/v1/places:searchText');
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 8, CURLOPT_POST => true,
            CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'X-Goog-Api-Key: ' . $cfg['key'], 'X-Goog-FieldMask: places.id,places.googleMapsUri'],
            CURLOPT_POSTFIELDS => json_encode(['textQuery' => NT_PLACE_NAME, 'locationBias' => ['circle' => ['center' => ['latitude' => NT_PLACE_LAT, 'longitude' => NT_PLACE_LNG], 'radius' => 2000.0]]]),
        ]);
        $res = json_decode((string)curl_exec($ch), true) ?: []; curl_close($ch);
        $found = '';
        foreach ($res['places'] ?? [] as $pl) {
            if (strpos($pl['googleMapsUri'] ?? '', NT_PLACE_CID) !== false) { $found = $pl['id']; break; }
        }
        if ($found === '') out(['reviews' => []]);
        @file_put_contents($idCache, $found);
        $cfg['placeId'] = $found;
    }
}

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
