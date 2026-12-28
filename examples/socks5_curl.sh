#!/bin/sh
# The h in socks5h lets the proxy look up the website's name. With socks5 your own computer does it
curl --silent --show-error --max-time 30 \
  --proxy "socks5h://${PROXY_HOST:-127.0.0.1:8899}" \
  --proxy-user "${PROXY_USER:-user}:${PROXY_PASS:-pass}" \
  "${TARGET:-https://example.com/}"
