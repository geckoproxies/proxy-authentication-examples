# Proxy authentication examples

Short, working examples of using an HTTP or SOCKS5 proxy **with a username and password**, in Python, Node.js, Java, Go, PHP, C#, Ruby, Rust and the command line. Each one was run against a proxy that prints what it receives, so the tables below show what the tools really do, not what we think they do.

They work with any proxy provider.

| Tool | HTTP proxy | SOCKS5 proxy |
|---|---|---|
| curl | [`curl.sh`](examples/curl.sh) | [`socks5_curl.sh`](examples/socks5_curl.sh) |
| GNU Wget 1.x | [`wget.sh`](examples/wget.sh) | no SOCKS5 support |
| Python requests | [`python_requests.py`](examples/python_requests.py) | [`socks5_requests.py`](examples/socks5_requests.py) |
| Python httpx | [`python_httpx.py`](examples/python_httpx.py) | [`socks5_httpx.py`](examples/socks5_httpx.py) |
| Python aiohttp | [`python_aiohttp.py`](examples/python_aiohttp.py) | [`socks5_aiohttp.py`](examples/socks5_aiohttp.py) |
| Python standard library | [`python_urllib.py`](examples/python_urllib.py) | not built in |
| Scrapy | [`python_scrapy.py`](examples/python_scrapy.py) | no, it speaks HTTP even to a `socks5://` address |
| Playwright for Python | [`python_playwright.py`](examples/python_playwright.py) | not with a password |
| Selenium with Chrome | [`python_selenium.py`](examples/python_selenium.py) | not with a password |
| Node.js with undici | [`node_undici.mjs`](examples/node_undici.mjs) | [`socks5_undici.mjs`](examples/socks5_undici.mjs) |
| Node.js with axios | [`node_axios.mjs`](examples/node_axios.mjs) | [`socks5_axios.mjs`](examples/socks5_axios.mjs) |
| Playwright for Node.js | [`playwright.mjs`](examples/playwright.mjs) | not with a password |
| Puppeteer | [`puppeteer.mjs`](examples/puppeteer.mjs) | not with a password |
| Java HttpClient | [`JavaHttpClient.java`](examples/JavaHttpClient.java) | no, see [below](#java-two-traps) |
| Java URLConnection | not tested | [`Socks5Java.java`](examples/Socks5Java.java) |
| Java OkHttp | [`OkHttpExample.java`](examples/OkHttpExample.java) | [`Socks5OkHttp.java`](examples/Socks5OkHttp.java) |
| Go net/http | [`go_http.go`](examples/go_http.go) | [`socks5_go.go`](examples/socks5_go.go) |
| PHP cURL | [`php_curl.php`](examples/php_curl.php) | [`socks5_php.php`](examples/socks5_php.php) |
| C# HttpClient (.NET) | [`csharp_httpclient.cs`](examples/csharp_httpclient.cs) | [`socks5_csharp.cs`](examples/socks5_csharp.cs) |
| Ruby Net::HTTP | [`ruby_net_http.rb`](examples/ruby_net_http.rb) | [`socks5_ruby.rb`](examples/socks5_ruby.rb) |
| Rust reqwest | [`rust_reqwest.rs`](examples/rust_reqwest.rs) | [`socks5_rust.rs`](examples/socks5_rust.rs) |

## Try it without a proxy account

`test-proxy.py` is a small proxy that asks for a login. It takes HTTP and SOCKS5 on the same port and needs only Python.

```sh
python test-proxy.py                  # terminal 1
python examples/python_requests.py    # terminal 2
python examples/socks5_requests.py
```

The first terminal shows what arrived:

```
connection 1  OK   CONNECT example.com:443  [user:pass]
connection 2  OK   SOCKS5 example.com:443  [user:pass]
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

To get the code with your own login already in it, use the [proxy code generator](https://geckoproxies.com/tools/proxy-code-generator). It writes HTTP and SOCKS5 code, runs in your browser and doesn't send your login anywhere.

## Does the tool read `HTTPS_PROXY` by itself?

A tool that ignores the variable doesn't warn you. It connects with your own IP address.

| Tool | Uses `HTTPS_PROXY` |
|---|---|
| curl | yes |
| requests, httpx, urllib | yes |
| Scrapy | yes |
| axios | yes |
| Rust reqwest | yes |
| Go, .NET HttpClient, PHP cURL | yes (in Go, only the default client and transport) |
| **GNU Wget 1.x** | **no**, only `https_proxy` in small letters |
| **aiohttp** | **no**, unless you create the session with `trust_env=True` |
| **Node.js `fetch`** | **no**, unless you set `NODE_USE_ENV_PROXY=1` |
| **undici, got** | **no**, set the proxy in your code |
| **Ruby Net::HTTP** | **no**, it reads `http_proxy`, for https pages too |
| **Java HttpClient, OkHttp** | **no**, set the proxy in your code |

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
| one Java `HttpClient`, `OkHttpClient`, Go `http.Client`, C# `HttpClient` or Rust `Client` | 1 |
| PHP cURL, one handle | 1 |
| PHP cURL, a new handle each time | 5 |
| Ruby `http.get()` five times | 5, or 1 after `http.start` |
| Selenium with Chrome, five pages in one tab or in five tabs | 1 |
| Selenium with Chrome, a new user context for each page | 5 |

If you want a new IP for each page, use one of the lines that says 5, or start a new session for each page.

Scrapy keeps its connections too, but loads several pages at the same time. With its default settings, 40 pages of one website went through 8 connections. With `CONCURRENT_REQUESTS=1`, five pages went through one.

In Selenium, a new user context also signs in to the proxy again in Chrome, so each one can have its own username. A new tab can't: the proxy only saw the first login. In Firefox, a new context opens a new connection but keeps the first login.

## Java: two traps

**Error 407 although the password is right.** Java's `HttpClient` doesn't send a proxy password for `https://` pages by default. There is no exception, only status 407 and an empty answer, while `http://` pages work. Put this line before the first request, or start Java with `-Djdk.http.auth.tunneling.disabledSchemes=`:

```java
System.setProperty("jdk.http.auth.tunneling.disabledSchemes", "");
```

**A SOCKS5 proxy that isn't used.** `HttpClient` ignores a `ProxySelector` that returns a SOCKS proxy. The page loads without an error, but with your own IP address. OkHttp and the older `URLConnection` do use the proxy.

Without an `Authenticator`, `URLConnection` sends the name of your computer account to a SOCKS5 proxy that asks for a login.

## axios: older versions don't use a tunnel

With the `proxy` option, axios 1.16.0 and older sends an `https://` request to the proxy unencrypted, as `GET https://...` instead of `CONNECT`. The proxy can read everything in it, and a strict proxy answers 400. Version 1.16.1 fixed this ([release notes](https://github.com/axios/axios/releases/tag/v1.16.1), "Proxy Cleartext Leak"). The 0.x line still does it, also in 0.36.0. We tried 13 versions from 0.27.2 to 1.23.0. You can see it in the first line `test-proxy.py` prints:

```
connection 1  OK   GET https://example.com/  [user:pass]          axios 1.16.0
connection 2  OK   CONNECT example.com:443  [user:pass]           axios 1.16.1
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
| OkHttp | `IOException: Failed to authenticate with proxy`. Without the stop line in the example, it sends the wrong login again and again |
| Rust reqwest | `ProxyAuthRequired`, inside a longer error |
| C# | `HttpRequestException: The proxy tunnel request to proxy '...' failed with status code '407'.` |
| Ruby | `407 "Proxy Authentication Required" (Net::HTTPClientException)` |

SOCKS5 has no status 407. The proxy closes the connection, and the messages are different:

| Tool | Message with SOCKS5 |
|---|---|
| curl, PHP cURL | `User was rejected by the SOCKS5 server (1 1).` In curl it is error 97 |
| httpx | `ProxyError: Invalid username/password` |
| aiohttp with aiohttp-socks | `ProxyError: Username and password authentication failure` |
| axios with socks-proxy-agent | `Socks5 Authentication failed` |
| undici | `fetch failed`, and further down `Socks5ProxyError: Authentication failed` |
| Java, also OkHttp | `SocketException: SOCKS : authentication failed` |
| Go | `username/password authentication failed` |
| C# | `SocksException: Failed to authenticate with the SOCKS server.` |
| Rust reqwest | `SocksConnect(V5(Auth(Failed)))` |

`Missing dependencies for SOCKS support` in requests is not about the password. Install `requests[socks]`.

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
| Go | name | name |
| C# | name | error, write `socks5://` |
| Rust reqwest | IP address | name |
| Chrome and Firefox | name | not tested |

Some tools have a setting instead of the two addresses:

| Tool | Who looks up the name |
|---|---|
| PHP cURL with `CURLPROXY_SOCKS5` | your computer |
| PHP cURL with `CURLPROXY_SOCKS5_HOSTNAME` | the proxy |
| Java `URLConnection` | your computer |
| Java OkHttp | the proxy |
| Ruby with socksify | the proxy |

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

## How much data does a new connection use?

Opening a secure connection uses data before the page arrives, and most proxies bill by data. We counted both directions for one new `https://` connection to each of 12 well-known websites, without the page itself:

| Tool | Middle value | Smallest to largest |
|---|---|---|
| curl 8.23 | 6.2 KB | 3.6 to 9.2 KB |
| requests | 5.7 KB | 3.6 to 7.1 KB |
| aiohttp | 5.8 KB | 3.6 to 7.2 KB |
| undici on Node.js 24 | 8.1 KB | 6.0 to 9.2 KB (9 websites) |

For normal pages this hardly matters. A million small API calls, each on its own connection, need about 6 GB for the connections alone. The longer version is in [How much proxy data do I need?](https://geckoproxies.com/blog/how-much-proxy-data-do-i-need#many-small-requests-count-the-connections-too)

## Tested with

The data per connection: 1 January 2027. Everything else, 26 to 28 December 2026: curl 8.23.0, GNU Wget 1.25.0, Python 3.12 with requests 2.34.2, httpx 0.29.0, aiohttp 3.14.5, Scrapy 2.20.0, Playwright 1.66.1 and Selenium 4.55.0, Node.js 24.19.0 with undici 8.14.1, axios 1.23.0, got 16.3.2, Playwright 1.66.1 and Puppeteer 26.3.0, both with Chrome 159, Firefox 162, Java 25 (Temurin 25.0.5), OkHttp 5.5.1, Go 1.27.5, PHP 8.6.1, .NET 10 (SDK 10.0.405), Ruby 4.1.0 and Rust 1.101.0 with reqwest 0.13.5. For SOCKS5: aiohttp-socks 0.12.0, socks-proxy-agent 10.1.1 and socksify 1.8.1. Other versions may behave differently. If you see something else, please open an issue with your version and the output of `test-proxy.py`.

## More

Longer guides with the same kind of tests:

- [Docker: where pull, build and run read the proxy](https://geckoproxies.com/blog/docker-proxy-username-password)
- [wget: which names it reads, and where the login goes](https://geckoproxies.com/blog/wget-proxy-username-password)
- [Selenium with a proxy login](https://geckoproxies.com/blog/selenium-proxy-authentication)
- [HTTP or SOCKS5: the full test](https://geckoproxies.com/blog/http-vs-socks5-proxy)
- [Proxy errors in Chrome and Firefox](https://geckoproxies.com/blog/chrome-proxy-errors)
- [HTTPS_PROXY not working? Which tools ignore it](https://geckoproxies.com/blog/https-proxy-ignored)
- [Proxy error codes explained](https://geckoproxies.com/blog/proxy-error-codes)
- [Which headers your browser or script sends](https://geckoproxies.com/tools/request-headers)

To test how your code handles a proxy that fails, use [broken-proxy](https://github.com/geckoproxies/broken-proxy).

Made by [GeckoProxies](https://geckoproxies.com). We sell proxies, but nothing here depends on ours. The examples and tests were written with the help of an AI assistant and run before publishing.

MIT license.
