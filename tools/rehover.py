"""Rest the mouse on every piece that reacts to it. Nothing may bounce again while the mouse is still.
   swapped: a timed redraw replaced the piece, so its hover starts over. edge: the hover moves the piece off the mouse, so it lets go and grabs again.
   python tools/rehover.py [widget ...]"""
import asyncio,pathlib,sys
from playwright.async_api import async_playwright
Q=sys.argv[1:] or ['clock&face='+f for f in 'moment cafe station shibuya city orbit blade'.split()]+['countdown&today=2027-03-17','semester&today=2027-03-17','menu','weather','map','music','roulette','units&today=2027-03-17','calendar&today=2027-03-17','header&h=todo','header&h=goals']
# first and last grid point that touches each piece, across and down: its four edges
FIND="""()=>{const B=document.querySelector('.s').getBoundingClientRect(),M=new Map();for(let y=B.top+3;y<B.bottom-2;y+=6)for(let x=B.left+3;x<B.right-2;x+=6){let e=document.elementFromPoint(x,y);if(e instanceof SVGElement)e=e.closest('.cog,button,a')||e;if(!e||e.matches('.s,.fr')||e instanceof SVGElement)continue;const v=M.get(e)||{l:[x,y],r:[x,y],t:[x,y],b:[x,y]};if(x<v.l[0])v.l=[x,y];if(x>v.r[0])v.r=[x,y];v.b=[x,y];M.set(e,v)}
 return[...M].map(([e,v])=>[(e.getAttribute('class')||e.tagName)+'|'+e.textContent.trim().slice(0,12),[v.l,v.r,v.t,v.b]])}"""
WATCH="""async([x,y,ms])=>{const c=[],n={},f=e=>{if(!/^(transform|scale|rotate|translate)$/.test(e.propertyName))return;const t=e.target;if(!c.includes(t)&&!t.contains(document.elementFromPoint(x,y)))return;const k=(t.getAttribute('class')||t.tagName)+(e.pseudoElement||'');n[k]=(n[k]||0)+1};for(let a=document.elementFromPoint(x,y);a&&!a.matches('.s');a=a.parentElement)c.push(a);document.addEventListener('transitionrun',f,true);await new Promise(r=>setTimeout(r,ms));document.removeEventListener('transitionrun',f,true);return[c.filter(e=>!e.isConnected).length,n]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();sem=asyncio.Semaphore(8);tot=[0,0]
    async def one(q,part):
      w=q.split('&')[0];W,H=(480,600) if w=='menu' else (1000,330) if w in('semester','music') else (1000,450) if w=='units' else (1000,171) if w=='header' else (720,475);tick=w in('clock','roulette')
      async with sem:
        g=await b.new_page(viewport={'width':W,'height':H});await g.goto(pathlib.Path(__file__).resolve().parent.parent.joinpath('src/live_test.html').as_uri()+'?w='+q);await g.wait_for_timeout(900);await g.mouse.move(W/2,H-3);await g.wait_for_timeout(700)
        P=await g.evaluate(FIND);seen={};[seen.setdefault(''.join('#' if c.isdigit() else c for c in k),(k,e)) for k,e in P];P=list(seen.values());C=[x for x in P if x[0].startswith('cog')];P=[x for x in P if x not in C];P=C+P[::max(1,-(-len(P)//16))]
        pts=[(k,s,x,y) for k,e in P for s,(x,y) in zip(('left','right','top','bottom'),e)][part[0]::part[1]];r=[]
        for i,(k,s,x,y) in enumerate(pts):
          await g.mouse.move(x,y);await g.wait_for_timeout(420);long=tick and i%4==part[0]%4
          v=await g.evaluate(WATCH,[x,y,1300 if long else 260])
          if v[0]:r.append(f'SWAPPED {k}');tot[0]+=1
          if max(v[1].values(),default=0)>3:r.append(f'EDGE {k} {s} {x:.0f},{y:.0f} {v[1]}');tot[1]+=1
        print('ok   ' if not r else 'LOOPS',q,part[0],len(pts),'spots',*['\n      '+x for x in r]);await g.close()
    await asyncio.gather(*[one(q,(i,2)) for q in Q for i in(0,1)]);print('swapped:',tot[0],'edges:',tot[1]);await b.close()
asyncio.run(main())
