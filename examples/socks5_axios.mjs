// npm install axios socks-proxy-agent
import axios from "axios";
import { SocksProxyAgent } from "socks-proxy-agent";

const { PROXY_HOST = "127.0.0.1:8899", PROXY_USER = "user", PROXY_PASS = "pass", TARGET = "https://example.com/" } = process.env;
const login = `${encodeURIComponent(PROXY_USER)}:${encodeURIComponent(PROXY_PASS)}`;

const agent = new SocksProxyAgent(`socks5h://${login}@${PROXY_HOST}`);

const response = await axios.get(TARGET, {
  httpAgent: agent,
  httpsAgent: agent,
  proxy: false, // or axios also reads HTTPS_PROXY
  timeout: 30_000,
});
console.log(response.status, response.data.length);
