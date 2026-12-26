# Standard library only
import os
import urllib.request
from urllib.parse import quote

host = os.environ.get("PROXY_HOST", "127.0.0.1:8899")
user = quote(os.environ.get("PROXY_USER", "user"), safe="")
password = quote(os.environ.get("PROXY_PASS", "pass"), safe="")
proxy = f"http://{user}:{password}@{host}"

opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
with opener.open(os.environ.get("TARGET", "https://example.com/"), timeout=30) as response:
    print(response.status, len(response.read()))
