# Proxy authentication examples

Short, working examples of using an HTTP proxy **with a username and password**. Each one was run against a proxy that prints what it receives, so the tables below show what the tools really do, not what we think they do.

They work with any proxy provider.

| Tool | Example |
|---|---|
| curl | [`curl.sh`](examples/curl.sh) |
| GNU Wget 1.x | [`wget.sh`](examples/wget.sh) |
| Python requests | [`python_requests.py`](examples/python_requests.py) |
| Python httpx | [`python_httpx.py`](examples/python_httpx.py) |
| Python aiohttp | [`python_aiohttp.py`](examples/python_aiohttp.py) |
| Python standard library | [`python_urllib.py`](examples/python_urllib.py) |
| Scrapy | [`python_scrapy.py`](examples/python_scrapy.py) |
| Playwright for Python | [`python_playwright.py`](examples/python_playwright.py) |
| Node.js with undici | [`node_undici.mjs`](examples/node_undici.mjs) |
| Node.js with axios | [`node_axios.mjs`](examples/node_axios.mjs) |
| Playwright for Node.js | [`playwright.mjs`](examples/playwright.mjs) |
| Puppeteer | [`puppeteer.mjs`](examples/puppeteer.mjs) |

## Try it without a proxy account

`test-proxy.py` is a small proxy that asks for a login. It needs only Python.

```sh
python test-proxy.py                  # terminal 1
python examples/python_requests.py    # terminal 2
```

The first terminal shows what arrived:

```
connection 1  OK   CONNECT example.com:443  [user:pass]
```

## Use it with your own proxy

```sh
export PROXY_HOST=proxy.example.com:8080
export PROXY_USER=your-username
export PROXY_PASS='your-password'
export TARGET=https://example.com/

sh examples/curl.sh
```

The examples handle special characters. We tested all of them with the password `p@s:s/#1%`.

To get the code with your own login already in it, use the [proxy code generator](https://geckoproxies.com/tools/proxy-code-generator). It runs in your browser and doesn't send your login anywhere.

## Does the tool read `HTTPS_PROXY` by itself?

A tool that ignores the variable doesn't warn you. It connects with your own IP address.

| Tool | Uses `HTTPS_PROXY` |
|---|---|
| curl | yes |
| requests, httpx, urllib | yes |
| Scrapy | yes |
| axios | yes |
| **GNU Wget 1.x** | **no**, only `https_proxy` in small letters |
| **aiohttp** | **no**, unless you create the session with `trust_env=True` |
| **Node.js `fetch`** | **no**, unless you set `NODE_USE_ENV_PROXY=1` |
| **undici, got** | **no**, set the proxy in your code |

## Do five requests come from one IP or five?

A rotating proxy usually picks a new IP for each connection. If your tool keeps the connection open, every request goes out through the same IP. We sent five requests to one website and counted the connections:

| Code | Connections |
|---|---|
| `requests.get()` five times | 5 |
| one `requests.Session()` | 1 |
| `httpx.get()` five times | 5 |
| one `httpx.Client()` | 1 |
| one `aiohttp.ClientSession()` | 1 |
| urllib, one opener | 5 |
| axios with the `proxy` option | 5 |
| undici, one `ProxyAgent` | 1 |
| Node.js `fetch` with `NODE_USE_ENV_PROXY=1` | 1 |
| curl, five addresses in one command | 1 |

If you want a new IP for each page, use one of the lines that says 5, or start a new session for each page.

Scrapy keeps its connections too, but loads several pages at the same time. With its default settings, 40 pages of one website went through 8 connections. With `CONCURRENT_REQUESTS=1`, five pages went through one.

## What a wrong password looks like

| Tool | Message |
|---|---|
| curl | `curl: (7) CONNECT tunnel failed, response 407` |
| wget with `-q` | nothing at all, only exit code 4 |
| requests | a long `ProxyError` that ends with `Tunnel connection failed: 407 Proxy Authentication Required` |
| httpx | `httpx.ProxyError: 407 Proxy Authentication Required` |
| aiohttp | `ClientHttpProxyError: 407, message='Proxy Authentication Required'` |
| urllib | `Tunnel connection failed: 407 Proxy Authentication Required` |
| Scrapy | tries three times, then logs `Error downloading` with a `TunnelError` |
| Playwright | `net::ERR_HTTP_RESPONSE_CODE_FAILURE` |
| undici | `TypeError: fetch failed`, and further down `Proxy response (407) !== 200 when HTTP Tunneling` |
| axios | `AxiosError: Request failed with status code 407` |
| Puppeteer | no error: `page.goto()` returns a response with status 407 |

Chrome always asks once without a login first. In Playwright and Puppeteer, a 407 in the proxy's log is normal if the next line says OK.

## Tested with

26 and 27 December 2026: curl 8.23.0, GNU Wget 1.25.0, Python 3.12 with requests 2.34.2, httpx 0.29.0, aiohttp 3.14.5, Scrapy 2.20.0 and Playwright 1.66.1, Node.js 24.19.0 with undici 8.14.1, axios 1.23.0, got 16.3.2, Playwright 1.66.1 and Puppeteer 26.3.0, both with Chrome 159. Other versions may behave differently. If you see something else, please open an issue with your version and the output of `test-proxy.py`.

## More

Longer guides with the same kind of tests:

- [Docker: where pull, build and run read the proxy](https://geckoproxies.com/blog/docker-proxy-username-password)
- [Selenium with a proxy login](https://geckoproxies.com/blog/selenium-proxy-authentication)
- [Proxy error codes explained](https://geckoproxies.com/blog/proxy-error-codes)

Made by [GeckoProxies](https://geckoproxies.com). We sell proxies, but nothing here depends on ours. The examples and tests were written with the help of an AI assistant and run before publishing.

MIT license.
