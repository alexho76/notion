"""Click and type through the widgets like a person and check what happens. Prints PASS/FAIL lines. With 1 or 2 behind it only that half, one after the other when the computer is busy."""
import asyncio,os
from playwright.async_api import async_playwright
U='file:///'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','src','live_test.html')).replace('\\','/')
OUT=os.environ.get('OUT','')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    def say(n,ok,x=''):print('PASS' if ok else 'FAIL',n,x)
    async def op(q,w,h):
      c=await b.new_context(viewport={'width':w,'height':h});pg=await c.new_page();pg.set_default_timeout(5000);pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)));await pg.route('**/*spotify*/**',lambda x:x.abort());await pg.goto(U+q);await pg.wait_for_timeout(900);return pg
    async def menu():
      pg=await op('?w=menu',480,600);n=await pg.evaluate("[...document.querySelectorAll('.mi')].map(a=>a.getAttribute('aria-label')+' -> '+a.getAttribute('href'))");say('menu rows',len(n)>=4,n)
      await pg.hover('.mh[data-k="1"] polygon');await pg.wait_for_timeout(500);s=await pg.evaluate("[...document.querySelectorAll('*')].filter(e=>e.scrollLeft||e.scrollTop).map(e=>e.className)");say('menu does not scroll sideways',not s,s)
      for _ in range(3):await pg.keyboard.press('Tab')
      await pg.wait_for_timeout(300);say('menu keyboard focus shows text',await pg.inner_text('.mds span')!='Pick a page',await pg.inner_text('.mds span'))
      if OUT:await pg.screenshot(path=f'{OUT}/m-focus.png')
    async def sem():
      pg=await op('?w=semester&today=2027-03-17',900,300);a=await pg.inner_text('.note');await pg.hover('.wk[data-n="9"]');await pg.wait_for_timeout(500);h=await pg.inner_text('.note');say('semester week hover shows its dates',h!=a and 'week 9' in h,h.replace('\n','|'))
      await pg.click('.wk[data-n="9"]');await pg.wait_for_timeout(400);say('semester week click does nothing',await pg.inner_text('.note')==h)
      for d in('2027-03-17','2027-03-31','2026-12-30','2027-06-02'):
        p2=await op('?w=semester&today='+d,900,300);z=await p2.evaluate("()=>{const r=document.querySelector('.mjp').getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}")
        await p2.mouse.move(*z);await p2.wait_for_timeout(1100);r1=await p2.evaluate("document.querySelector('.mjp').getBoundingClientRect().left");await p2.evaluate("()=>{window.minY=1e9;const f=()=>{const r=document.querySelector('.mjp').getBoundingClientRect();window.minY=Math.min(window.minY,r.top+r.height/2);requestAnimationFrame(f)};f()}");await p2.mouse.click(*z);await p2.wait_for_timeout(1100)
        up=z[1]-await p2.evaluate("window.minY");say('semester bus stays put on hover and jumps on a real click '+d,abs(r1-z[0]+60)<25 and up>20,(round(r1-z[0]),round(up)))
      await pg.mouse.move(300,20);await pg.wait_for_timeout(600);say('semester board goes back after hover',await pg.inner_text('.note')==a)
      if OUT:await pg.screenshot(path=f'{OUT}/s-click.png')
    async def cd():
      pg=await op('?w=countdown&today=2027-03-17',900,594);a=await pg.inner_text('.s');await pg.keyboard.press('e');await pg.wait_for_timeout(300);await pg.click('.nx');await pg.wait_for_timeout(700);say('countdown NEXT changes the date',await pg.inner_text('.s')!=a)
    async def size():
      for q in('menu','map','music','roulette','units','header&h=courses','semester','countdown','clock','weather'):
        pg=await op('?w='+q,400,300);await pg.set_viewport_size({'width':1600,'height':800});await pg.wait_for_timeout(900);n=await pg.evaluate("document.querySelectorAll('.s').length");say('resize '+q,n==1 and not pg.errs,pg.errs)
        if OUT:await pg.screenshot(path=f'{OUT}/z-{q[:4]}.png')
    async def sett():
      pg=await op('?w=menu',480,600);await pg.hover('.s');await pg.evaluate("document.querySelector('.cog').click()");await pg.wait_for_timeout(500);await pg.fill('.set textarea','Test line one | #x | Someone');await pg.keyboard.press('Tab');await pg.evaluate("document.querySelector('.cog').click()");await pg.wait_for_timeout(900);say('settings really disappear',not await pg.is_visible('.set'));say('own menu link from settings shows','Test line one' in await pg.inner_text('.s'));await pg.reload();await pg.wait_for_timeout(900);say('own menu link survives reload','Test line one' in await pg.inner_text('.s'))
    async def close():
      for q in('menu','map','music','roulette','units','weather','countdown','clock','semester','header&h=courses','header&h=goals','calendar'):
        pg=await op('?w='+q,900,300);C="document.querySelector('.cog').click()";await pg.evaluate(C);await pg.wait_for_timeout(400);a=await pg.is_visible('.set');await pg.evaluate(C);await pg.wait_for_timeout(700);say('settings open and close '+q,a and not await pg.is_visible('.set'))
    async def gal():
      pg=await op('',1500,1000);n=await pg.evaluate("[...document.querySelectorAll('.s')].map(s=>s.dataset.w)");say('gallery loads',len(n)>5 and not pg.errs,[n,pg.errs])
      if OUT:await pg.screenshot(path=f'{OUT}/gal.png',full_page=True)
    async def g(f):
      try:await f()
      except Exception as e:say(f.__name__,False,str(e)[:300])
    G=((menu,sem,cd),(size,sett,close,gal));k=os.sys.argv[1:];await asyncio.gather(*map(g,G[int(k[0])-1] if k else G[0]+G[1]));await b.close()
asyncio.run(main())
