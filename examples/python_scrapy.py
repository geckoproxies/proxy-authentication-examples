# pip install scrapy
# Run it with: scrapy runspider python_scrapy.py
import os
from urllib.parse import quote

import scrapy

host = os.environ.get("PROXY_HOST", "127.0.0.1:8899")
user = quote(os.environ.get("PROXY_USER", "user"), safe="")
password = quote(os.environ.get("PROXY_PASS", "pass"), safe="")


class ExampleSpider(scrapy.Spider):
    name = "example"

    async def start(self):
        yield scrapy.Request(
            os.environ.get("TARGET", "https://example.com/"),
            meta={"proxy": f"http://{user}:{password}@{host}"},  # Scrapy moves the login into a header
        )

    def parse(self, response):
        yield {"status": response.status, "length": len(response.text)}
