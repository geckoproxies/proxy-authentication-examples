# pip install playwright && playwright install chromium
import os

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(proxy={
        "server": f"http://{os.environ.get('PROXY_HOST', '127.0.0.1:8899')}",
        "username": os.environ.get("PROXY_USER", "user"),
        "password": os.environ.get("PROXY_PASS", "pass"),
    })
    page = browser.new_page()
    response = page.goto(os.environ.get("TARGET", "https://example.com/"), timeout=30_000)
    print(response.status, page.title())
    browser.close()
