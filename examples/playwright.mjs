// npm install playwright && npx playwright install chromium
import { chromium } from "playwright";

const { PROXY_HOST = "127.0.0.1:8899", PROXY_USER = "user", PROXY_PASS = "pass", TARGET = "https://example.com/" } = process.env;

const browser = await chromium.launch({
  proxy: { server: `http://${PROXY_HOST}`, username: PROXY_USER, password: PROXY_PASS },
});
const page = await browser.newPage();
const response = await page.goto(TARGET, { timeout: 30_000 });
console.log(response.status(), await page.title());
await browser.close();
