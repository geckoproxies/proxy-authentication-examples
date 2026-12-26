#!/bin/sh
# curl: --proxy-user takes the password as it is, no URL encoding needed
curl --silent --show-error --max-time 30 \
  --proxy "http://${PROXY_HOST:-127.0.0.1:8899}" \
  --proxy-user "${PROXY_USER:-user}:${PROXY_PASS:-pass}" \
  "${TARGET:-https://example.com/}"
