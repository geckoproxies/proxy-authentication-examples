// npm install axios  (1.16.1 or newer: older versions send https pages to the proxy unencrypted)
import axios from "axios";

const { PROXY_HOST = "127.0.0.1:8899", PROXY_USER = "user", PROXY_PASS = "pass", TARGET = "https://example.com/" } = process.env;
const [host, port] = PROXY_HOST.split(":");

const response = await axios.get(TARGET, {
  proxy: { protocol: "http", host, port: Number(port), auth: { username: PROXY_USER, password: PROXY_PASS } },
  timeout: 30_000,
});
console.log(response.status, response.data.length);
