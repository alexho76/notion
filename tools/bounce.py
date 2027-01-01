"""The mouse comes to rest just inside the edge of every piece that has its own hover. The hover may never let go of a mouse that is not moving.
   Every hover rule in the page is looked up by itself, so a new piece is checked without adding it here.
   python tools/bounce.py [widget ...] [part/of]   (the calendar and the map have many pieces: use parts, a run cut off by a time limit reports a crashed page)"""
import asyncio,pathlib,sys
from playwright.async_api import async_playwright
ALL=['clock&face='+f for f in 'moment cafe station shibuya city orbit blade'.split()]+['countdown','semester','menu','weather','map','music','roulette','units','calendar']+['header&h='+h for h in 'todo goals schedule reminders courses database'.split()]
# the pieces: every selector up to its :hover, except the widget itself. One piece for each class name
FIND=r"""()=>{const S=document.querySelector('.s'),sel=new Set(),split=q=>{const o=[];let d=0,c='';for(const k of q){if(k==='('||k==='[')d++;if(k===')'||k===']')d--;if(k===','&&!d){o.push(c);c=''}else c+=k}o.push(c);return o};
 const walk=R=>{for(const r of R){if(r.selectorText&&r.selectorText.includes(':hover')){for(const q of split(r.selectorText)){let m=/^(.*?[^\s>+~]*):hover/.exec(q);while(m&&/\((?!.*\))[^)]*$/.test(m[1]))m=[0,m[1].replace(/[^\s>+~]*:(has|is|not|where)\([^)]*$/,'').trim()||'x'];if(m&&!m[1].includes(':hover'))sel.add(m[1].trim())}}if(r.cssRules)walk(r.cssRules)}};
 for(const s of document.styleSheets)try{walk(s.cssRules)}catch(e){}
 const seen={},out=[];window.__p=[];for(const q of sel){let L=[];try{L=S.querySelectorAll(q)}catch(e){continue}for(const e of L){if(e.contains(S)||e.matches('.fr,.egi')||e.closest('.ofl'))continue;/* .ofl: orbit's stars fly past the mouse by themselves */const r=e.getBoundingClientRect();if(r.width<5||r.height<5||r.width>innerWidth*.9||getComputedStyle(e).pointerEvents==='none'&&!e.querySelector('*'))continue;const k=(e.getAttribute('class')||e.tagName).replace(/\d+/g,'#');const n=seen[k]=(seen[k]||0)+1;if(n>(k.startsWith('egg')?30:4)||__p.includes(e))continue;__p.push(e);out.push(k+'|'+(e.textContent||'').trim().slice(0,10))}}return out}"""
# where the piece ends along a line from its middle, while the widget is hovered and the piece is not
EDGE="""([i,a])=>{const e=__p[i];if(!e||!e.isConnected)return null;const r=e.getBoundingClientRect(),hit=(x,y)=>{const q=document.elementFromPoint(x,y);return q&&e.contains(q)},l=Math.max(1,r.left),t=Math.max(1,r.top),R=Math.min(innerWidth-1,r.right),B=Math.min(innerHeight-1,r.bottom),s=Math.max(3,Math.min(8,(R-l)/12,(B-t)/12));let x0=1e9,x1=-1,y0=1e9,y1=-1;
 /* only the part that can be pointed at counts: a charm on a long thread is small */for(let y=t+1;y<B;y+=s)for(let x=l+1;x<R;x+=s)if(hit(x,y)){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}if(x1<0)return null;
 let ux=Math.cos(a)*(x1-x0+4),uy=Math.sin(a)*(y1-y0+4);const cx=(x0+x1)/2,cy=(y0+y1)/2,n=Math.hypot(ux,uy);ux/=n;uy/=n;/* a wide piece is tried at its ends as well */for(let d=Math.hypot(x1-x0,y1-y0)/2+9;d>0;d-=1){const x=cx+ux*d,y=cy+uy*d;if(hit(x,y))return[x-ux*.6,y-uy*.6]}return null}"""
WATCH="""([i,ms])=>new Promise(ok=>{const e=__p[i],t0=performance.now();let on=e.matches(':hover'),n=0,was=on;const f=()=>{const h=e.matches(':hover');if(h!==was){n++;was=h}if(performance.now()-t0<ms)requestAnimationFrame(f);else ok([on,n,e.isConnected])};requestAnimationFrame(f)})"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();sem=asyncio.Semaphore(2);tot=[0,0]
    async def one(q,part,of):
      w=q.split('&')[0];W,H=(480,600) if w=='menu' else (1000,330) if w in('semester','music') else (1000,450) if w=='units' else (1000,171) if w=='header' else (880,600) if w=='calendar' else (720,475)
      async with sem:
        async def fresh():
          g=await b.new_page(viewport={'width':W,'height':H});await g.goto(pathlib.Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()+'?w='+q+('' if w in('clock','header') else '&today=2027-03-17')+('&at=12:20' if w=='clock' else ''));await g.wait_for_timeout(900);await g.mouse.move(3,H-3);await g.wait_for_timeout(1100)
          return g,await g.evaluate(FIND)
        g,P=await fresh();bad={};n=0
        for i,k in enumerate(P):
          if i%of!=part:continue
          for j in range(9):
            await g.mouse.move(3,H-3);await g.wait_for_timeout(380)
            pt=await g.evaluate(EDGE,[i,j*.6981+.1])
            if not pt or not(0<pt[0]<W and 0<pt[1]<H):continue
            await g.mouse.move(*pt);n+=1;v=await g.evaluate(WATCH,[i,400])
            if v[1]>=2:bad.setdefault(k,[]).append(f'{pt[0]:.0f},{pt[1]:.0f}x{v[1]}')
        tot[0]+=n;tot[1]+=len(bad);print('FAIL' if bad else 'PASS','no bounce',q,f'{part+1}/{of}',n,'spots',*[f'\n      {k}: '+' '.join(v) for k,v in bad.items()],flush=True);await g.close()
    a=sys.argv[1:];pt=[tuple(map(int,x.split('/'))) for x in a if '/' in x];a=[x for x in a if '/' not in x] or ALL;await asyncio.gather(*[one(q,k-1,of) for q in a for k,of in(pt or[(1,2),(2,2)])]);print('spots',tot[0],'bouncing pieces:',tot[1]);await b.close()
asyncio.run(main())
