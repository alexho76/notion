"""Random moves and clicks all over every widget, at several hours. Lists every script error and every widget that ends up empty."""
import asyncio,os,random,sys
from playwright.async_api import async_playwright
U='file:///'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','live_test.html').replace('\\','/')
Q=['clock&face=%s&at=%s'%(f,h) for f in 'moment cafe station shibuya city orbit blade'.split() for h in('06:40','12:40','18:40','23:40')]+['header&h='+h for h in 'todo schedule courses database reminders goals'.split()]+['countdown','weather','roulette','menu','units','map','music','semester','calendar']
Q=[q for q in Q if not sys.argv[1:] or any(a in q for a in sys.argv[1:])]  # words in the address, e.g. face=city
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']);sem=asyncio.Semaphore(4);bad=0
    async def go(q):
      nonlocal bad
      async with sem:
        r=random.Random(q);W,H=(480,600) if q=='menu' else (880,600) if q in('map','calendar') else (880,290) if q in('semester','music') else (1000,450) if q=='units' else (1000,171) if q.startswith('header') else (600,396)
        c=await b.new_context(viewport={'width':W,'height':H});g=await c.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)[:140]))
        await g.route('**/api.open-meteo.com/**',lambda r:r.fulfill(path=os.path.join(os.path.dirname(os.path.abspath(__file__)),'weather-rain.json'),content_type='application/json'));await g.route('https://open.spotify.com/**',lambda r:r.abort());c.on('page',lambda n:asyncio.ensure_future(n.close()) if n is not g else None)
        await g.goto(U+'?w='+q,timeout=20000);await g.wait_for_timeout(500);await g.evaluate("document.addEventListener('click',e=>{if(e.target.closest('a'))e.preventDefault()},true)")
        for _ in range(38):
          x,y=r.randint(4,W-45 if _%2 else W-60),r.randint(4,H-5);await g.mouse.move(x,y);await g.wait_for_timeout(25)
          if r.random()<.8:await g.mouse.click(x,y)
          await g.wait_for_timeout(45)
        await g.wait_for_timeout(300);n=await g.evaluate("document.querySelectorAll('.s .fr *').length");ok=not err and n>20;bad+=not ok;print('PASS' if ok else 'FAIL','monkey',q,'' if ok else (n,sorted(set(err))[:3]),flush=True);await c.close()
    await asyncio.gather(*map(go,Q));print('bad:',bad);await b.close()
asyncio.run(main())
