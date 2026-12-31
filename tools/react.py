"""Point at every separate piece of every widget and list the ones that do nothing."""
import asyncio,os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__));U='file:///'+os.path.join(H,'..','src','live_test.html').replace('\\','/')
Q=['countdown&today=2027-03-17','semester&today=2027-03-17','menu','weather','map','music','roulette','units','header&h=courses','header&h=goals']+['clock&face='+f for f in 'moment cafe station shibuya city orbit blade'.split()]
P=".hd,.tg,.it,.wk:not(.now),.mjp,.mi,.mini,.qpad,.qnm,.cdots,.fday,.note,.bkm,.mds,.dun,.dstub,.ex,.bill,.mtm"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']);sem=asyncio.Semaphore(4)
    async def go(q):
      async with sem:
        w=q.split('&')[0];W,HH=(480,600) if w=='menu' else (1000,330) if w in('semester','music') else (1000,171) if q=='header&h=courses' else (760,240) if w=='header' else (720,475)
        pg=await b.new_page(viewport={'width':W,'height':HH});await pg.route('**/api.open-meteo.com/**',lambda r:r.fulfill(path=os.path.join(H,'weather-rain.json'),content_type='application/json'));await pg.goto(U+'?w='+q);await pg.mouse.move(3,HH-3);await pg.wait_for_timeout(1200)
        T="i=>{const e=[...document.querySelectorAll('.s .fr :is(%s)')][i],c=getComputedStyle(e),b=getComputedStyle(e,'::before');return[c.transform,c.scale,c.rotate,c.translate,b.opacity].join()}"%P
        L=await pg.evaluate("()=>[...document.querySelectorAll('.s .fr :is(%s)')].map((e,i)=>{const r=e.getBoundingClientRect();return{i,n:e.className+' '+e.textContent.trim().slice(0,16),x:r.x+r.width/2,y:r.y+r.height/2,v:r.width>0&&!e.closest('.flipw')}})"%P);dead=[];hid=[]
        for l in L:
          if not l['v'] or not(2<l['x']<W-2 and 2<l['y']<HH-2):continue
          await pg.mouse.move(3,HH-3);await pg.wait_for_timeout(330);a=await pg.evaluate(T,l['i']);await pg.mouse.move(l['x'],l['y']);await pg.wait_for_timeout(330)
          if await pg.evaluate(T,l['i'])==a:dead.append(l['n'])
        print(q,len(L),'pieces;','no reaction:',dead or 'none');await pg.close()
    await asyncio.gather(*map(go,Q));await b.close()
asyncio.run(main())
