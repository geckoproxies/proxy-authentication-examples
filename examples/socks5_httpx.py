# pip install "httpx[socks]"
import os

import httpx

proxy = httpx.Proxy(
    f"socks5h://{os.environ.get('PROXY_HOST', '127.0.0.1:8899')}",
    auth=(os.environ.get("PROXY_USER", "user"), os.environ.get("PROXY_PASS", "pass")),
)

with httpx.Client(proxy=proxy, timeout=30) as client:
    response = client.get(os.environ.get("TARGET", "https://example.com/"))
    print(response.status_code, len(response.text))
