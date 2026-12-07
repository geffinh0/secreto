import asyncio, sys
from rec2 import *
JS="[...document.querySelectorAll('flt-semantics')].map(e=>(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,38).replace(/\\n/g,' ')+'|'+e.getAttribute('role')+'|'+Math.round(e.getBoundingClientRect().left)+','+Math.round(e.getBoundingClientRect().top)+','+Math.round(e.getBoundingClientRect().width)).filter(s=>s[0]!='|' && !s.startsWith('Entre') )"
async def labels(pg):
    L=await pg.evaluate(JS); seen=[]; 
    for x in L:
        if x not in seen: seen.append(x)
    print(seen)
async def aboot(pg):
    await pg.add_init_script(RIPPLE)
    await pg.goto("http://localhost:3000/#/admin",wait_until="networkidle"); await pg.wait_for_timeout(5000)
    await mobile(pg); await pg.wait_for_timeout(1200); await prep(pg)
async def alogin(pg,r=None):
    await pg.mouse.move(150,248,steps=6); await pg.mouse.click(150,248); await pg.wait_for_timeout(500); await typ(pg,"admin",110); await pg.wait_for_timeout(300)
    await pg.mouse.move(150,362,steps=6); await pg.mouse.click(150,362); await pg.wait_for_timeout(500); await typ(pg,"Admin-Demo-123!",80); await pg.wait_for_timeout(500)
    await tapt(pg,"Entrar","exact",wait=3000); await prep(pg)
async def adclip(name,fn,dsf="2"):
    os.environ["DSF"]=dsf
    async with async_playwright() as p:
        b,ctx,pg=await new_ctx(p,state=False); await aboot(pg)
        r=Rec(pg,name)
        try: await fn(pg,r,ctx)
        finally:
            if r.frames: await r.stop()
        await b.close()
async def probe(pg,r,ctx):
    await alogin(pg); await labels(pg)
    await tapt(pg,"Agências","in",wait=1500); await prep(pg); await labels(pg)
    await tapt(pg,"Criar agência",wait=1200); await prep(pg); await labels(pg)
    await pg.screenshot(path="/tmp/adm1.png")
if __name__=="__main__":
    asyncio.run(adclip("probe",probe))
