# pip install aiohttp aiohttp-socks
import asyncio
import os

import aiohttp
from aiohttp_socks import ProxyConnector, ProxyType


async def main():
    host, port = os.environ.get("PROXY_HOST", "127.0.0.1:8899").split(":")
    connector = ProxyConnector(
        proxy_type=ProxyType.SOCKS5,
        host=host,
        port=int(port),
        username=os.environ.get("PROXY_USER", "user"),
        password=os.environ.get("PROXY_PASS", "pass"),
        rdns=True,  # the proxy looks up the website's name
    )
    timeout = aiohttp.ClientTimeout(total=30)
    async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
        async with session.get(os.environ.get("TARGET", "https://example.com/")) as response:
            print(response.status, len(await response.text()))


asyncio.run(main())
