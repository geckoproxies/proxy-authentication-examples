// npm install undici
import { ProxyAgent, fetch } from "undici";

const { PROXY_HOST = "127.0.0.1:8899", PROXY_USER = "user", PROXY_PASS = "pass", TARGET = "https://example.com/" } = process.env;

const dispatcher = new ProxyAgent({
  uri: `http://${PROXY_HOST}`,
  token: `Basic ${Buffer.from(`${PROXY_USER}:${PROXY_PASS}`).toString("base64")}`,
});

const response = await fetch(TARGET, { dispatcher, signal: AbortSignal.timeout(30_000) });
console.log(response.status, (await response.text()).length);
await dispatcher.close();
