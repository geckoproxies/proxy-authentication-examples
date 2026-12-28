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
| Selenium with Chrome | [`python_selenium.py`](examples/python_selenium.py) |
| Node.js with undici | [`node_undici.mjs`](examples/node_undici.mjs) |
| Node.js with axios | [`node_axios.mjs`](examples/node_axios.mjs) |
| Playwright for Node.js | [`playwright.mjs`](examples/playwright.mjs) |
| Puppeteer | [`puppeteer.mjs`](examples/puppeteer.mjs) |
| Java HttpClient | [`JavaHttpClient.java`](examples/JavaHttpClient.java) |
| Go net/http | [`go_http.go`](examples/go_http.go) |
| PHP cURL | [`php_curl.php`](examples/php_curl.php) |
| C# HttpClient (.NET) | [`csharp_httpclient.cs`](examples/csharp_httpclient.cs) |
| Ruby Net::HTTP | [`ruby_net_http.rb`](examples/ruby_net_http.rb) |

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
| Go, .NET HttpClient, PHP cURL | yes (in Go, only the default client and transport) |
| **GNU Wget 1.x** | **no**, only `https_proxy` in small letters |
| **aiohttp** | **no**, unless you create the session with `trust_env=True` |
| **Node.js `fetch`** | **no**, unless you set `NODE_USE_ENV_PROXY=1` |
| **undici, got** | **no**, set the proxy in your code |
| **Ruby Net::HTTP** | **no**, it reads `http_proxy`, for https pages too |
| **Java HttpClient** | **no**, set the proxy in your code |

The tools also read `NO_PROXY`, the list of addresses that skip the proxy, in different ways. The [NO_PROXY tester](https://geckoproxies.com/tools/no-proxy-tester) shows which ones would skip it for your address.

PAC files (`proxy.pac`) are for browsers. curl doesn't read them. Chrome doesn't accept a login in the file: the entry is dropped and the page opens without the proxy. You can try a file in the [PAC file tester](https://geckoproxies.com/tools/pac-tester).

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
| one Java `HttpClient`, Go `http.Client` or C# `HttpClient` | 1 |
| PHP cURL, one handle | 1 |
| PHP cURL, a new handle each time | 5 |
| Ruby `http.get()` five times | 5, or 1 after `http.start` |
| Selenium with Chrome, five pages in one tab or in five tabs | 1 |
| Selenium with Chrome, a new user context for each page | 5 |

If you want a new IP for each page, use one of the lines that says 5, or start a new session for each page.

Scrapy keeps its connections too, but loads several pages at the same time. With its default settings, 40 pages of one website went through 8 connections. With `CONCURRENT_REQUESTS=1`, five pages went through one.

In Selenium, a new user context also signs in to the proxy again in Chrome, so each one can have its own username. A new tab can't: the proxy only saw the first login. In Firefox, a new context opens a new connection but keeps the first login.

## Java: error 407 although the password is right

Java's `HttpClient` doesn't send a proxy password for `https://` pages by default. There is no exception, only status 407 and an empty answer, while `http://` pages work. Put this line before the first request, or start Java with `-Djdk.http.auth.tunneling.disabledSchemes=`:

```java
System.setProperty("jdk.http.auth.tunneling.disabledSchemes", "");
```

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
| Selenium with Chrome | sends the wrong login again and again, then `net::ERR_TOO_MANY_RETRIES` |
| Puppeteer | no error: `page.goto()` returns a response with status 407 |
| Java 25 | five tries, then an `IOException` that doesn't mention the proxy: `Cannot invoke "jdk.internal.net.http.ExchangeImpl.cancel(java.io.IOException)" because "exch.exchImpl" is null` |
| Go | `Get "https://example.com/": Proxy Authentication Required` |
| PHP cURL | `CONNECT tunnel failed, response 407` |
| C# | `HttpRequestException: The proxy tunnel request to proxy '...' failed with status code '407'.` |
| Ruby | `407 "Proxy Authentication Required" (Net::HTTPClientException)` |

Chrome always asks once without a login first. In Playwright and Puppeteer, a 407 in the proxy's log is normal if the next line says OK.

On an `https://` address, a status code in a normal response comes from the website. If the proxy refuses, curl, requests and Node.js `fetch` report an error instead of a page. With curl you can print both answers:

```sh
curl -sS -o /dev/null -w "proxy: %{http_connect}  website: %{http_code}\n" \
  -x http://user:pass@127.0.0.1:8899 https://example.com/
```

## `socks5://` or `socks5h://`: who looks up the website's name?

If your tool looks up the name itself, your own DNS server sees which sites you open. We checked what each tool sends to a SOCKS5 proxy:

| Tool | With `socks5://` | With `socks5h://` |
|---|---|---|
| curl | IP address | name |
| requests | IP address | name |
| curl_cffi | IP address | name |
| Node.js and axios with socks-proxy-agent | IP address | name |
| httpx | name | name |
| aiohttp with aiohttp-socks | name | error, write `socks5://` |
| undici | name | error, write `socks5://` |
| Chrome and Firefox | name | not tested |

Chrome and Firefox can't sign in to a SOCKS5 proxy with a password. Use the proxy as an HTTP proxy there, if it allows that.

## Is HTTP or SOCKS5 faster?

For each new connection, the tool and the proxy talk to each other before the website is involved. We counted the trips there and back:

| | Trips |
|---|---|
| HTTP with a password: curl, Python, Node.js | 1 |
| HTTP with a password: Chromium and Firefox | 2, they try without the login first |
| SOCKS5 without a password: Chrome and Firefox | 2 |
| SOCKS5 with a password | 3 |

With 100 ms of extra delay on the way to the proxy, curl needed 0.81 s to get a secure connection over HTTP and 1.06 s over SOCKS5 (middle value of 12 runs each). This only counts when a connection is opened. After that, both just pass the data along.

## Tested with

26 to 28 December 2026: curl 8.23.0, GNU Wget 1.25.0, Python 3.12 with requests 2.34.2, httpx 0.29.0, aiohttp 3.14.5, Scrapy 2.20.0, Playwright 1.66.1 and Selenium 4.55.0, Node.js 24.19.0 with undici 8.14.1, axios 1.23.0, got 16.3.2, Playwright 1.66.1 and Puppeteer 26.3.0, both with Chrome 159, Firefox 162, Java 25 (Temurin 25.0.5), Go 1.27.5, PHP 8.6.1, .NET 10 (SDK 10.0.405) and Ruby 4.1.0. Other versions may behave differently. If you see something else, please open an issue with your version and the output of `test-proxy.py`.

## More

Longer guides with the same kind of tests:

- [Docker: where pull, build and run read the proxy](https://geckoproxies.com/blog/docker-proxy-username-password)
- [Selenium with a proxy login](https://geckoproxies.com/blog/selenium-proxy-authentication)
- [HTTP or SOCKS5: the full test](https://geckoproxies.com/blog/http-vs-socks5-proxy)
- [Proxy errors in Chrome and Firefox](https://geckoproxies.com/blog/chrome-proxy-errors)
- [Proxy error codes explained](https://geckoproxies.com/blog/proxy-error-codes)
- [Which headers your browser or script sends](https://geckoproxies.com/tools/request-headers)

To test how your code handles a proxy that fails, use [broken-proxy](https://github.com/geckoproxies/broken-proxy).

Made by [GeckoProxies](https://geckoproxies.com). We sell proxies, but nothing here depends on ours. The examples and tests were written with the help of an AI assistant and run before publishing.

MIT license.
