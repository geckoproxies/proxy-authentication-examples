// npm install puppeteer
import puppeteer from "puppeteer";

const { PROXY_HOST = "127.0.0.1:8899", PROXY_USER = "user", PROXY_PASS = "pass", TARGET = "https://example.com/" } = process.env;

// Chrome ignores a login inside --proxy-server, so it goes into page.authenticate()
const browser = await puppeteer.launch({ args: [`--proxy-server=http://${PROXY_HOST}`] });
const page = await browser.newPage();
await page.authenticate({ username: PROXY_USER, password: PROXY_PASS });
const response = await page.goto(TARGET, { timeout: 30_000 });
console.log(response.status(), await page.title());
await browser.close();
