import asyncio
from rec import *
async def main():
    async with async_playwright() as p:
        b,ctx,pg=await new_ctx(p,state=False); await boot(pg)
        await pg.mouse.click(195,449); await pg.keyboard.type("aurora",delay=30)
        await pg.mouse.click(195,540); await pg.keyboard.type("Senha-Demo-123",delay=30)
        await pg.mouse.click(195,611); await pg.wait_for_timeout(5000)
        await ctx.storage_state(path=OUT+"/state.json"); await pg.screenshot(path=OUT+"/login_check.png"); await b.close()
asyncio.run(main())
