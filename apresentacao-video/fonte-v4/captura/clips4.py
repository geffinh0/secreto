import asyncio, sys
from rec2 import *
async def k13(pg,r,ctx):
    await tapt(pg,"Mais","exact",wait=1300); await prep(pg)
    await tapt(pg,"Configurações",wait=2200); await prep(pg)
    await r.start(); await idle(pg,1500)
    await scroll_by(pg,120,6); await idle(pg,800); await prep(pg)
    await tapt(pg,"Escuro","exact",wait=2500); await prep(pg)
    await idle(pg,1500)
    await tapt(pg,"Painel","exact",wait=2200); await prep(pg); await idle(pg,1500)
    await tapt(pg,"Moderação","exact",wait=2200); await prep(pg); await idle(pg,1500)
    await tapt(pg,"Mais","exact",wait=1500); await prep(pg); await idle(pg,600)
    await tapt(pg,"Configurações",wait=1800); await prep(pg)
    await scroll_by(pg,120,6); await idle(pg,500); await prep(pg)
    await tapt(pg,"Claro","exact",wait=2500); await idle(pg,1500)
which=sys.argv[1:]
M={"k13":k13}
async def main():
    for k in which:
        print("==",k); await clip(k,M[k],state=True)
asyncio.run(main())
