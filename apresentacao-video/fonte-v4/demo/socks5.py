import asyncio, struct, sys
async def pipe(r, w):
    try:
        while True:
            d = await r.read(65536)
            if not d: break
            w.write(d); await w.drain()
    except Exception: pass
    finally:
        try: w.close()
        except Exception: pass
async def handle(r, w):
    try:
        ver, n = struct.unpack("!BB", await r.readexactly(2)); methods = await r.readexactly(n)
        if 2 in methods:
            w.write(b"\x05\x02"); await w.drain()
            v, ul = struct.unpack("!BB", await r.readexactly(2)); await r.readexactly(ul)
            pl = (await r.readexactly(1))[0]; await r.readexactly(pl)
            w.write(b"\x01\x00")
        else:
            w.write(b"\x05\x00")
        await w.drain()
        ver, cmd, _, atyp = struct.unpack("!BBBB", await r.readexactly(4))
        if atyp == 1: host = ".".join(map(str, await r.readexactly(4)))
        elif atyp == 3: host = (await r.readexactly((await r.readexactly(1))[0])).decode()
        else: host = ":".join("%02x" % b for b in await r.readexactly(16))
        port = struct.unpack("!H", await r.readexactly(2))[0]
        rr, ww = await asyncio.open_connection("127.0.0.1" if host.endswith("proxy.exemplo") else host, port)
        w.write(b"\x05\x00\x00\x01\x00\x00\x00\x00\x00\x00"); await w.drain()
        await asyncio.gather(pipe(r, ww), pipe(rr, w))
    except Exception:
        try: w.close()
        except Exception: pass
async def main(ports):
    servers = [await asyncio.start_server(handle, "127.0.0.1", p) for p in ports]
    await asyncio.gather(*[s.serve_forever() for s in servers])
asyncio.run(main([int(p) for p in sys.argv[1:]]))
