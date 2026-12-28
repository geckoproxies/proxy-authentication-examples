"""A small HTTP and SOCKS5 proxy that asks for a login and prints every request it gets.

    python test-proxy.py            # listens on 127.0.0.1:8899, login user / pass

Point a tool at http://user:pass@127.0.0.1:8899 or socks5://user:pass@127.0.0.1:8899
and watch what really arrives:
whether the tool uses the proxy at all, which login it sends, and how many
connections it opens. Only the Python standard library is needed.
"""
import asyncio
import base64
import ipaddress
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8899
LOGIN = sys.argv[2] if len(sys.argv) > 2 else "user:pass"
count = 0


async def pump(reader, writer):
    try:
        while data := await reader.read(65536):
            writer.write(data)
            await writer.drain()
    except OSError:
        pass
    finally:
        writer.close()


async def socks5(reader, writer, number):
    async def field():  # one byte with the length, then the text
        return await reader.readexactly((await reader.readexactly(1))[0])

    if 2 not in await field():  # the ways to sign in that the tool offers, 2 = username and password
        print(f"connection {number}  NO   SOCKS5  [no login]", flush=True)
        writer.write(b"\x05\xff")
        await writer.drain()
        return writer.close()
    writer.write(b"\x05\x02")
    await reader.readexactly(1)
    login = f"{(await field()).decode()}:{(await field()).decode()}"
    ok = login == LOGIN
    writer.write(b"\x01\x00" if ok else b"\x01\x01")
    await writer.drain()
    if not ok:
        print(f"connection {number}  NO   SOCKS5  [{login}]", flush=True)
        return writer.close()
    kind = (await reader.readexactly(4))[3]  # 1 = IPv4, 3 = name, 4 = IPv6
    if kind == 3:
        host = (await field()).decode()
    else:
        host = str(ipaddress.ip_address(await reader.readexactly(4 if kind == 1 else 16)))
    port = int.from_bytes(await reader.readexactly(2), "big")
    print(f"connection {number}  OK   SOCKS5 {host}:{port}  [{login}]", flush=True)
    far_reader, far_writer = await asyncio.open_connection(host, port)
    writer.write(b"\x05\x00\x00\x01" + bytes(6))
    await writer.drain()
    await asyncio.gather(pump(reader, far_writer), pump(far_reader, writer))


async def handle(reader, writer):
    global count
    count += 1
    number = count
    try:
        first = await reader.readexactly(1)
        if first == b"\x05":
            return await socks5(reader, writer, number)
        while True:
            head = (first + await reader.readuntil(b"\r\n\r\n")).decode("latin1")
            first = b""
            lines = head.split("\r\n")
            method, target, _ = lines[0].split(" ", 2)
            headers = {k.lower(): v.strip() for k, v in (l.split(":", 1) for l in lines[1:] if ":" in l)}
            sent = headers.get("proxy-authorization", "")
            login = base64.b64decode(sent.split()[1]).decode() if sent.lower().startswith("basic ") else "no login"
            ok = login == LOGIN
            print(f"connection {number}  {'OK ' if ok else '407'}  {method} {target}  [{login}]", flush=True)
            if not ok:
                writer.write(b'HTTP/1.1 407 Proxy Authentication Required\r\n'
                             b'Proxy-Authenticate: Basic realm="test"\r\nContent-Length: 0\r\n\r\n')
                await writer.drain()
                continue
            if method != "CONNECT":
                writer.write(b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: 13\r\n\r\nvia the proxy")
                await writer.drain()
                continue
            host, port = target.rsplit(":", 1)
            far_reader, far_writer = await asyncio.open_connection(host, int(port))
            writer.write(b"HTTP/1.1 200 OK\r\n\r\n")
            await writer.drain()
            await asyncio.gather(pump(reader, far_writer), pump(far_reader, writer))
            return
    except (asyncio.IncompleteReadError, OSError, ValueError):
        writer.close()


async def main():
    server = await asyncio.start_server(handle, "127.0.0.1", PORT)
    print(f"listening on 127.0.0.1:{PORT} (HTTP and SOCKS5)  login {LOGIN}", flush=True)
    await server.serve_forever()


try:
    asyncio.run(main())
except KeyboardInterrupt:
    pass
