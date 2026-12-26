#!/bin/sh
# GNU Wget 1.x: the variable names must be in small letters, HTTPS_PROXY is ignored
export http_proxy="http://${PROXY_HOST:-127.0.0.1:8899}"
export https_proxy="$http_proxy"
wget -qO- --timeout=30 \
  --proxy-user="${PROXY_USER:-user}" --proxy-password="${PROXY_PASS:-pass}" \
  "${TARGET:-https://example.com/}"
