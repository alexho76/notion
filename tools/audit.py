"""Measure every widget at Notion embed size: smallest text, click targets, text cut off, things without a hover reaction.
usage: audit.py [OUTDIR for close-up pictures]"""
import asyncio,os,sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__));U='file:///'+os.path.join(H,'..','src','live_test.html').replace('\\','/');OUT=sys.argv[1] if len(sys.argv)>1 else ''
# name, query, embed width, height: widths match the dashboard's columns
L=[('units','units',700,350),('calendar','calendar',800,545),('countdown','countdown',400,264),('semester','semester',800,264),('weather','weather',400,264),('menu','menu',320,400),('map','map',800,545),('music','music',800,264),('roulette','roulette',400,264)]
L+=[('clock-'+f,'clock&face='+f,400,264) for f in 'moment cafe station shibuya city orbit blade'.split()]
L+=[('head-'+h,'header&h='+h,800,137) for h in 'courses schedule todo'.split()]+[('head-'+h,'header&h='+h,320,101) for h in 'database reminders goals'.split()]
JS="""()=>{const s=document.querySelector('.s'),b=s.getBoundingClientRect(),T={},small=[],cut=[],btn=[];
const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const t=n.textContent.trim();if(!t)continue;const e=n.parentElement;if(e.closest('.set,.msg,style,.ob:not(.on),.sb'))continue;const c=getComputedStyle(e);if(c.visibility==='hidden'||c.display==='none')continue;
 const r=document.createRange();r.selectNodeContents(n);const q=r.getBoundingClientRect();if(!q.width)continue;let k=1,p=e;while(p&&p!==s){const m=new DOMMatrix(getComputedStyle(p).transform);k*=Math.hypot(m.a,m.b);const sc=getComputedStyle(p).scale;if(sc!=='none')k*=parseFloat(sc);p=p.parentElement}
 const px=parseFloat(c.fontSize)*k;if(px<11)small.push(t.slice(0,18)+' '+px.toFixed(1));if(q.right>b.right+3||q.left<b.left-3||q.bottom>b.bottom+3||q.top<b.top-3)cut.push(t.slice(0,18)+` L${(q.left-b.left).toFixed(0)} T${(q.top-b.top).toFixed(0)} R${(b.right-q.right).toFixed(0)} B${(b.bottom-q.bottom).toFixed(0)}`)}
s.querySelectorAll('button,a').forEach(e=>{if(e.closest('.set'))return;const q=e.getBoundingClientRect();if(q.width&&(q.width<24||q.height<24))btn.push((e.getAttribute('aria-label')||e.textContent||e.className).slice(0,18)+` ${q.width.toFixed(0)}x${q.height.toFixed(0)}`)});
const u=a=>[...new Set(a)];return{small:u(small).slice(0,14),cut:u(cut).slice(0,10),btn:u(btn).slice(0,8),nsmall:small.length}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']);sem=asyncio.Semaphore(4)
    async def go(n,q,w,h):
      async with sem:
        c=await b.new_context(viewport={'width':w+100,'height':h+100},device_scale_factor=2);pg=await c.new_page()
        async def r(x):await x.fulfill(path=os.path.join(H,'weather-rain.json'),content_type='application/json')
        await pg.route('**/api.open-meteo.com/**',r)
        await pg.goto(U+f'?w={q}&theme=sakura&mode=night&today=2027-03-17');await pg.add_style_tag(content=f'html,body{{height:auto}}.s{{width:{w}px!important;height:{h}px!important}}');await pg.mouse.move(w+60,h+60);await pg.wait_for_timeout(1500)
        d=await pg.evaluate(JS)
        if OUT:await pg.screenshot(path=f'{OUT}/{n}.png',clip={'x':0,'y':0,'width':w,'height':h})
        await c.close();return f'{n} ({w}x{h})\n  small text ({d["nsmall"]}): {d["small"]}\n  cut off: {d["cut"]}\n  small buttons: {d["btn"]}'
    for x in await asyncio.gather(*[go(*l) for l in L]):print(x)
    await b.close()
asyncio.run(main())
