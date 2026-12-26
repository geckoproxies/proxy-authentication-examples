# pip install aiohttp  (3.14 or newer; older versions use proxy_auth=aiohttp.BasicAuth(...))
import asyncio
import os

import aiohttp


async def main():
    login = aiohttp.encode_basic_auth(os.environ.get("PROXY_USER", "user"), os.environ.get("PROXY_PASS", "pass"))
    timeout = aiohttp.ClientTimeout(total=30)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(
            os.environ.get("TARGET", "https://example.com/"),
            proxy=f"http://{os.environ.get('PROXY_HOST', '127.0.0.1:8899')}",
            proxy_headers={"Proxy-Authorization": login},
        ) as response:
            print(response.status, len(await response.text()))


asyncio.run(main())
