"""City: go through all eight programmes, each at another hour. On each: click four spots beside Futaba and one on her. Beside her must keep the channel, on her must change it."""
import asyncio,os
from playwright.async_api import async_playwright
U='file:///'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','live_test.html').replace('\\','/')
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();err=[];sem=asyncio.Semaphore(3)
    async def one(n,h):
      async with sem:
        g=await b.new_page(viewport={'width':600,'height':396});g.on('pageerror',lambda e:err.append(str(e)));await g.goto(U+'?w=clock&face=city&today=2027-04-20&at='+h);await g.mouse.move(45,150);await g.wait_for_timeout(700)
        for _ in range(n):await g.mouse.click(155,150);await g.wait_for_timeout(120)
        c="[...document.querySelectorAll('.xch')].filter(e=>e.style.display!=='none').map(e=>e.dataset.c)[0]||'deep'";a=await g.evaluate(c);k=[]
        for x,y in((40,150),(290,100),(275,210),(35,200)):await g.mouse.click(x,y);await g.wait_for_timeout(450);k.append(await g.evaluate(c)==a)
        await g.mouse.click(155,150);await g.wait_for_timeout(500);z=await g.evaluate(c);print('PASS' if all(k) and z!=a else 'FAIL',h,a,k,'on her ->',z,flush=True);await g.close()
    await asyncio.gather(*map(one,range(8),('06:40','09:40','12:40','15:40','18:40','21:40','23:40','02:40')));print('errors',len(err),err[:2]);await b.close()
asyncio.run(asyncio.wait_for(m(),55))
