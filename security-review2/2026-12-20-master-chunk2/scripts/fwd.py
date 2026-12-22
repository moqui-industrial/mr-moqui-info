# TCP forwarder: listen on 0.0.0.0:443 in the client namespace and pass each connection to the server's 8443 untouched,
# so a client can use https://demo.moqui.org/ (no port), as behind Cloudflare. Usage: python3 -I fwd.py <server ip>
import asyncio, sys
target = sys.argv[1]
async def pipe(r, w):
    try:
        while (d := await r.read(65536)): w.write(d); await w.drain()
    finally: w.close()
async def handle(cr, cw):
    sr, sw = await asyncio.open_connection(target, 8443)
    await asyncio.gather(pipe(cr, sw), pipe(sr, cw), return_exceptions=True)
async def main():
    s = await asyncio.start_server(handle, '0.0.0.0', 443)
    async with s: await s.serve_forever()
asyncio.run(main())
