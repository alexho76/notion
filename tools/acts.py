"""Time of day: touch every person and thing in all eight scenes. Each one must do something of its own, and everything must be back in place afterwards."""
import asyncio,os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__));U='file:///'+os.path.join(H,'..','index.html').replace('\\','/')
T=['01:40','06:20','09:30','12:20','15:40','18:30','21:10','23:30'];BAD=0
async def main():
  global BAD
  async with async_playwright() as p:
    b=await p.chromium.launch();sem=asyncio.Semaphore(4)
    async def go(t):
      global BAD
      async with sem:
        g=await b.new_page(viewport={'width':600,'height':396});E=[];g.on('pageerror',lambda e:E.append(str(e)[:160]))
        await g.goto(U+'?w=clock&face=moment&at='+t);await g.wait_for_timeout(900)
        r=await g.evaluate("""async()=>{const w=t=>new Promise(r=>setTimeout(r,t)),R=document.querySelector('.mrm'),A=[...R.querySelectorAll('.egg')],D=A.filter(e=>e.dataset.do),st=()=>[...R.querySelectorAll('[data-q]')].map(e=>(e.getAttribute('transform')||'')+'|'+(e.getAttribute('opacity')||'')+'|'+e.style.display);
          const quiet=A.filter(e=>!e.dataset.do&&/p-still/.test(e.getAttribute('class'))&&!e.querySelector('.sil')).length,own=new Set(D.map(e=>e.dataset.do)),s0=st(),dead=[];
          const click=e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true}));
          for(const n of own){const e=D.find(q=>q.dataset.do===n),a=st().join();click(e);let ch=0;for(let i=0;i<14&&!ch;i++){await w(60);ch=st().join()!==a}if(!ch)dead.push(n)}
          await w(6600);const s1=st(),left=s0.filter((x,i)=>x!==s1[i]).length;
          /* the copies: every balloon, every cone */
          for(const e of D){click(e)}await w(6600);const s2=st(),left2=s0.filter((x,i)=>x!==s2[i]).length;
          return{all:A.length,own:[...own],dead,left,left2,quiet,stars:R.querySelectorAll('.brp').length,words:/RANK|KINDNESS|GUTS|CHARM|BOND|KNOWLEDGE|PROFICIENCY/.test(document.querySelector('.s').textContent)}}""")
        ok=not(E or r['dead'] or r['left'] or r['left2'] or r['quiet'] or r['stars'] or r['words']);BAD+=not ok
        print('PASS' if ok else 'FAIL','acts',t,r['all'],'pieces;',' '.join(r['own']),'' if ok else {k:r[k] for k in('dead','left','left2','quiet','stars','words')},E[:2]);await g.close()
    await asyncio.gather(*map(go,T));await b.close();print('bad',BAD)
asyncio.run(main())
