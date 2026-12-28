// npm install undici (its SOCKS5 support is experimental and prints a warning)
import { Socks5ProxyAgent, fetch } from "undici";

const { PROXY_HOST = "127.0.0.1:8899", PROXY_USER = "user", PROXY_PASS = "pass", TARGET = "https://example.com/" } = process.env;
const login = `${encodeURIComponent(PROXY_USER)}:${encodeURIComponent(PROXY_PASS)}`;

const dispatcher = new Socks5ProxyAgent(`socks5://${login}@${PROXY_HOST}`);

const response = await fetch(TARGET, { dispatcher, signal: AbortSignal.timeout(30_000) });
console.log(response.status, (await response.text()).length);
await dispatcher.close();
