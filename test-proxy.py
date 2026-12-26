"""A small HTTP proxy that asks for a login and prints every request it gets.

    python test-proxy.py            # listens on 127.0.0.1:8899, login user / pass

Point a tool at http://user:pass@127.0.0.1:8899 and watch what really arrives:
whether the tool uses the proxy at all, which login it sends, and how many
connections it opens. Only the Python standard library is needed.
"""
import asyncio
import base64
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


async def handle(reader, writer):
    global count
    count += 1
    number = count
    try:
        while True:
            head = (await reader.readuntil(b"\r\n\r\n")).decode("latin1")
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
    print(f"listening on http://127.0.0.1:{PORT}  login {LOGIN}", flush=True)
    await server.serve_forever()


try:
    asyncio.run(main())
except KeyboardInterrupt:
    pass
