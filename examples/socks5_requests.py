# pip install "requests[socks]"
import os
from urllib.parse import quote

import requests

host = os.environ.get("PROXY_HOST", "127.0.0.1:8899")
user = quote(os.environ.get("PROXY_USER", "user"), safe="")
password = quote(os.environ.get("PROXY_PASS", "pass"), safe="")
proxy = f"socks5h://{user}:{password}@{host}"

response = requests.get(
    os.environ.get("TARGET", "https://example.com/"),
    proxies={"http": proxy, "https": proxy},  # set both, or https pages go direct
    timeout=30,
)
print(response.status_code, len(response.text))
