import asyncio, sys
from adm import *
async def tapany(pg,names,**kw):
    for n in names:
        if await pos(pg,n,kw.get("mode","in")):
            await tapt(pg,n,kw.get("mode","in"),wait=kw.get("wait",1500)); await prep(pg); return n
    print("none of",names); await labels(pg)
async def a01(pg,r,ctx):
    await r.start(); await idle(pg,2200)
    await alogin(pg); await idle(pg,2500)
    await scroll_by(pg,420,14); await idle(pg,1500); await scroll_by(pg,-420,14); await idle(pg,1000)
async def a02(pg,r,ctx):
    await alogin(pg); await r.start(); await idle(pg,800)
    await tapt(pg,"Agências","in",wait=1800); await prep(pg); await idle(pg,1500)
    await tapt(pg,"Criar agência","exact",wait=1200); await prep(pg)
    await pg.mouse.move(195,405,steps=6); await pg.mouse.click(195,405); await pg.wait_for_timeout(500)
    await typ(pg,"Agência Horizonte",90); await pg.wait_for_timeout(700)
    await pg.screenshot(path="/tmp/a02_dialog.png")
    await tapt(pg,"Criar agência","exact",nth=0,wait=300,dy=0) if False else None
    p=await pg.evaluate(FIND,["Criar agência","exact",0]); print("btns",await pg.evaluate("[...document.querySelectorAll('flt-semantics')].filter(e=>e.getAttribute('role')=='button').map(e=>(e.textContent||'').slice(0,20)+'@'+Math.round(e.getBoundingClientRect().top))"))
    await pg.mouse.click(215,486); await pg.wait_for_timeout(2500); await prep(pg); await idle(pg,2200)
    await labels(pg)
    await tapany(pg,["Concluir","Fechar","Entendi","OK","Pronto"],wait=1500)
    await idle(pg,800)
    await scroll_by(pg,300,10); await idle(pg,1200)
    await tapany(pg,["Aceitar cadastros de Agência Aurora"],wait=1800); await idle(pg,1200)
    await tapany(pg,["Aceitar cadastros de Agência Aurora"],wait=1500); await idle(pg,800)
    await scroll_by(pg,300,10); await idle(pg,1200)
    await tapany(pg,["Copiar código"],wait=1800); await idle(pg,1200)
    await tapany(pg,["Gerar novo código"],wait=1800); await idle(pg,2200); await labels(pg)
    await tapany(pg,["Cancelar"],wait=1500); await idle(pg,1000)
async def a03(pg,r,ctx):
    await alogin(pg); await r.start(); await idle(pg,1500)
    await scroll_by(pg,380,12); await idle(pg,1500); await scroll_by(pg,-380,12); await idle(pg,600)
    await pg.mouse.move(195,290,steps=6); await pg.mouse.click(195,290); await pg.wait_for_timeout(500); await typ(pg,"lun",200); await idle(pg,2200)
    await tapany(pg,["Estúdio Lume","Agência Aurora"],mode="exact",wait=1500) if False else None
    await idle(pg,800)
    await tapany(pg,["Liberar troca de senha"],wait=2000); await idle(pg,2200)
    await tapany(pg,["Gerar senha provisória"],wait=2500); await idle(pg,3500); await labels(pg)
    await tapany(pg,["Fechar","Concluir"],wait=1500); await idle(pg,1500)
async def a04(pg,r,ctx):
    api("POST","/robot/start",{"livestream_id":"live1"})
    await alogin(pg); await r.start(); await idle(pg,1500)
    await tapt(pg,"Sessões ativas","in",wait=2200); await prep(pg); await idle(pg,2500)
    for t,(n,x) in enumerate([("u31","Oi gente"),("u32","spam spam"),("u33","que chata"),("u34","boa live")]):
        chat(n,"Visitante"+str(t),x); await idle(pg,1500)
    await tapt(pg,"Atualizar","exact",wait=2500); await prep(pg); await idle(pg,3000)
    await tapt(pg,"Usuários","in",wait=2000); await idle(pg,1500)
    await tapt(pg,"Sessões ativas","in",wait=2000); await idle(pg,2500)
async def a05(pg,r,ctx):
    await alogin(pg); await r.start(); await idle(pg,600)
    await tapt(pg,"Agências","in",wait=1800); await prep(pg); await idle(pg,1200)
    await scroll_by(pg,380,12); await idle(pg,2500)
    await tapt(pg,"Adicionar IP","in",wait=1500); await prep(pg)
    await pg.screenshot(path="/tmp/a05_dialog.png")
    lp=await pos(pg,"Endereço do proxy"); fy=lp[1]+40
    await pg.mouse.move(195,fy,steps=6); await pg.mouse.click(195,fy); await pg.wait_for_timeout(600)
    await typ(pg,"socks5h://agencia:senha@br-rj-01.proxy.exemplo:1083",45); await pg.wait_for_timeout(900)
    await labels(pg)
    await tapany(pg,["Testar e adicionar"],mode="exact",wait=4500); await idle(pg,2500); await labels(pg)
M={"a01":a01,"a02":a02,"a03":a03,"a04":a04,"a05":a05}
async def main():
    for k in sys.argv[1:]:
        print("==",k); await adclip(k,M[k])
asyncio.run(main())
