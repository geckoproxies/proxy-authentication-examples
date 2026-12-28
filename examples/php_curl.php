<?php
// php examples/php_curl.php (needs the curl extension)
$ch = curl_init(getenv('TARGET') ?: 'https://example.com/');
curl_setopt_array($ch, [
    CURLOPT_PROXY => 'http://' . (getenv('PROXY_HOST') ?: '127.0.0.1:8899'),
    CURLOPT_PROXYUSERNAME => getenv('PROXY_USER') ?: 'user',
    CURLOPT_PROXYPASSWORD => getenv('PROXY_PASS') ?: 'pass',
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 30,
    // "unable to get local issuer certificate" on Windows? Add this line (PHP 8.2 or newer):
    // CURLOPT_SSL_OPTIONS => CURLSSLOPT_NATIVE_CA,
]);
$body = curl_exec($ch);
echo $body === false ? curl_error($ch) : curl_getinfo($ch, CURLINFO_RESPONSE_CODE) . ' ' . strlen($body), "\n";
