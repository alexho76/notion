"""City: her screen shows TAKE YOUR HEART at all eight times, now and 20 seconds later, a click puts on the next programme and it stays (also when the widget is rebuilt in another size),
   and nothing of the old water and boat is left. The traffic moves, stops at the light, and cars in one lane never touch."""
import asyncio,pathlib
from playwright.async_api import async_playwright
U=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri();T=('01:40','06:20','09:30','12:20','15:40','18:30','21:10','23:30')
ON="()=>[...document.querySelectorAll('.xch')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.dataset.c)[0]"
LEFT="()=>document.querySelectorAll('.xbt,.xbd,.xbn,.xpf,.xfl,.crf,.cwt,.crp,[data-lf=ctw]').length+[...document.querySelectorAll('[aria-label]')].filter(e=>/boat|water|river/i.test(e.getAttribute('aria-label'))).length"
CARS="()=>{let bad=0,x=[];document.querySelectorAll('.xln').forEach(l=>{const b=[...l.children].filter(e=>e.style.display!=='none').map(e=>{const w=e.querySelectorAll('circle'),m=e.transform.baseVal.consolidate().matrix,q=[...w].map(c=>+c.getAttribute('cx'));return[m.e+Math.min(...q.map(v=>v*m.a)),m.e+Math.max(...q.map(v=>v*m.a))]}).sort((a,b)=>a[0]-b[0]);b.forEach((v,i)=>{x.push(v[0]);if(i&&v[0]<b[i-1][1])bad++})});return[bad,x.length,x.reduce((a,b)=>a+b,0)]}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();bad=0
    async def one(h):
      nonlocal bad
      g=await b.new_page(viewport={'width':600,'height':396});err=[];g.on('pageerror',lambda e:err.append(str(e)[:200]));await g.goto(f'{U}?w=clock&face=city&today=2027-04-20&at={h}');await g.wait_for_timeout(700)
      a=await g.evaluate(ON);c0=await g.evaluate(CARS);await g.mouse.move(420,220);hit=0
      for _ in range(20):await g.wait_for_timeout(950);hit+=(await g.evaluate(CARS))[0]
      z=await g.evaluate(ON);c1=await g.evaluate(CARS);left=await g.evaluate(LEFT);await g.mouse.click(155,150);await g.wait_for_timeout(500);n=await g.evaluate(ON)
      await g.evaluate("document.querySelector('.xcr').dispatchEvent(new MouseEvent('click',{bubbles:true}))");await g.mouse.move(5,5);await g.wait_for_timeout(7000);n2=await g.evaluate(ON)
      await g.set_viewport_size({'width':900,'height':420});await g.wait_for_timeout(1500);n3=await g.evaluate(ON)
      R={'starts with the calling card':a=='dusk','still there after 20 s':z=='dusk','click: next, and it stays':n==n2==n3=='dawn','no water, no boat':left==0,'traffic moves':c0[1]>0 and c0[2]!=c1[2],'cars never touch':hit==0,'no errors':not err}
      for k,v in R.items():bad+=not v
      print('PASS' if all(R.values()) else 'FAIL',h,[k for k,v in R.items() if not v],(a,z,n,n2,n3,left,hit,c1[1],err[:2]) if not all(R.values()) else f'{c1[1]} cars',flush=True);await g.close()
    await asyncio.gather(*map(one,T));print('bad:',bad);await b.close()
asyncio.run(main())
