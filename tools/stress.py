"""Rough handling: click fast, press keys, odd input, dates at the edges, midnight, no network. Prints PASS/FAIL."""
import asyncio,os,sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__));U='file:///'+os.path.join(H,'..','src','live_test.html').replace('\\','/');PART=[int(v) for v in sys.argv.pop(1).split('/')] if len(sys.argv)>1 and '/' in sys.argv[1] and sys.argv[1][0].isdigit() else [1,1];OUT=sys.argv[1] if len(sys.argv)>1 else ''
COG="document.querySelector('.cog').click()"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']);sem=asyncio.Semaphore(4);last={}
    def say(n,ok,x=''):print('PASS' if ok else 'FAIL',n,x)
    async def op(q,w=800,h=527,wx='rain',**k):
      # one page open per job: close the job's last page first, so animated pages never pile up
      j=asyncio.current_task();old=last.pop(j,None)
      if old:await old.close()
      c=await b.new_context(viewport={'width':w,'height':h},**k);last[j]=c;pg=await c.new_page();pg.set_default_timeout(12000);pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)));await pg.route('**/*spotify*/**',lambda x:x.abort())
      async def r(x):
        if wx=='fail':await x.abort()
        elif wx=='junk':await x.fulfill(body='{}',content_type='application/json')
        else:await x.fulfill(path=os.path.join(H,f'weather-{wx}.json'),content_type='application/json')
      await pg.route('**/api.open-meteo.com/**',r);await pg.goto(U+q);await pg.wait_for_timeout(1000);return pg
    async def shot(pg,n):
      if OUT:await pg.screenshot(path=f'{OUT}/x-{n}.png')
    async def setbox(pg,sel,v):
      await pg.evaluate(COG);await pg.wait_for_timeout(300);await pg.fill('.set '+sel,v);await pg.keyboard.press('Tab');await pg.wait_for_timeout(200);await pg.evaluate(COG);await pg.wait_for_timeout(900)
    async def cd_spam():
      pg=await op('?w=countdown&today=2027-03-17')
      for _ in range(25):await pg.click('.nx',delay=5)
      await pg.wait_for_timeout(700);say('countdown 25 fast clicks',not pg.errs and len(await pg.inner_text('.s'))>10,pg.errs);await shot(pg,'cd-spam')
      f=await pg.evaluate("document.activeElement.className");say('countdown nothing keeps focus after click','mini' not in f,f)
    async def cd_wrap():
      pg=await op('?w=countdown&today=2027-03-17');a=await pg.inner_text('.s');seen=[a];
      for k in range(20):
        await pg.click('.nx');await pg.wait_for_timeout(260);t=await pg.inner_text('.s');seen.append(t)
        if t==a:break
      say('countdown NEXT loops back to the first',seen[-1]==a,f'{len(seen)-1} steps')
    async def cd_bad():
      pg=await op('?w=countdown&today=2027-03-17');await setbox(pg,'textarea','hello\n2027-13-45 nope\n2027-04-10 A really very long event name for the final group presentation\n2027-03-17 Today thing\n2020-01-01 Old');await shot(pg,'cd-bad');say('countdown odd dates ignored',not pg.errs and 'nope' not in await pg.inner_text('.s'),pg.errs)
      await pg.click('.nx');await pg.wait_for_timeout(700);await shot(pg,'cd-long')
    async def cd_none():
      pg=await op('?w=countdown&today=2027-03-17');await setbox(pg,'textarea','2020-01-01 Old');await shot(pg,'cd-none');say('countdown with nothing coming up',not pg.errs,(await pg.inner_text('.s'))[:80].replace('\n','|')+str(pg.errs))
    async def sem_all():
      pg=await op('?w=semester&today=2027-03-17',800,264);bad=[]
      for n in range(1,13):
        await pg.hover(f'.wk[data-n="{n}"]',force=True);ok=0
        for _ in range(5):  # the bus sits over the current week and bobs, so its label can take a moment
          await pg.wait_for_timeout(100)
          if f'week {n}' in await pg.inner_text('.note'):ok=1;break
        if not ok:bad.append(n)
      say('semester every week shows its dates on hover',not pg.errs and not bad,bad or pg.errs)
      a=await pg.inner_text('.s');await pg.mouse.move(300,20);await pg.wait_for_timeout(700);c=await pg.inner_text('.s');say('semester goes back to now after hover',a!=c and 'mid-sem' in c,c.replace('\n','|')[:90]);await shot(pg,'sem-back')
      for _ in range(12):await pg.click('.mjp',force=True,delay=5)
      await pg.wait_for_timeout(1500);say('semester bus 12 fast clicks',not pg.errs and await pg.evaluate("document.querySelectorAll('.mdu').length")==0,pg.errs)
    async def menu_many():
      pg=await op('?w=menu',480,600);await setbox(pg,'textarea','\n'.join(f'{n} | https://example.com/{n[:3]} | Open {n}' for n in 'Mathematics,Computing,Physics,Calendar,Schedule,Goals,Shopping,Extracurriculars'.split(',')));await shot(pg,'m-8');h=await pg.evaluate("[...document.querySelectorAll('.mi')].map(a=>a.href+a.target+a.rel)");say('menu 8 links, open in a new tab',len(h)==8 and all('_blank' in x for x in h),len(h))
      await setbox(pg,'textarea','Go | javascript:window.hacked=1 | x');h=await pg.evaluate("document.querySelector('.mi').getAttribute('href')");say('menu refuses script links',not(h or '').lower().startswith('javascript'),h);await shot(pg,'m-1')
    async def wx():
      for k in('fail','junk'):
        pg=await op('?w=weather',440,290,wx=k);say('weather '+k+' is graceful',not pg.errs,pg.errs);await shot(pg,'w-'+k)
      pg=await op('?w=weather',440,290)
      for _ in range(12):await pg.click('.mr',delay=5)
      await pg.wait_for_timeout(700);say('weather 12 fast MORE clicks',not pg.errs,pg.errs);await shot(pg,'w-spam')
    async def clocks():
      async def one(f):
        c=await b.new_context(viewport={'width':440,'height':290});pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));await pg.clock.install(time=__import__('datetime').datetime(2027,3,16,12,59,50,tzinfo=__import__('datetime').timezone.utc));await pg.goto(U+f);await pg.wait_for_timeout(700);await pg.clock.run_for(3000);await pg.wait_for_timeout(300);T="document.querySelector('.s').innerText+[...document.querySelectorAll('.cd')].map(e=>e.className).join()";a=await pg.evaluate(T);await pg.clock.run_for(75000);await pg.wait_for_timeout(300);z=await pg.evaluate(T);say('passes Melbourne midnight '+f,not errs and a!=z,errs);await shot(pg,'mid-'+''.join(x for x in f if x.isalnum())[1:14]);await c.close()
      await asyncio.gather(*[one(f) for f in ['?w=clock&face='+x for x in 'moment cafe station shibuya city orbit blade'.split()]+['?w=countdown','?w=calendar']])
    async def both():
      for f in 'moment cafe station shibuya city orbit blade'.split():
        bad=[]
        pg=await op('?w=clock&face='+f,440,290)
        for h in range(24):
          await pg.goto(U+f'?w=clock&face={f}&at={h:02}:48:30');await pg.wait_for_timeout(130)
          r=await pg.evaluate('''()=>{const p=part(+P.get('at').slice(0,2)),t=document.querySelector('.fr').innerText.toUpperCase().replace(/\\s/g,''),B=document.querySelector('.s').getBoundingClientRect(),out=[...document.querySelectorAll('.fr .tg,.fr .hd .ls,.fr .bpt,.fr .bpt b')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&(q.left<B.left-1||q.right>B.right+1||q.top<B.top-1||q.bottom>B.bottom+1)}).map(e=>e.innerText.replace(/\\s+/g,' '));return[t.includes(p[1].replace(' ','')),/48/.test(t),out.join('/')]}''')
          if not r[0] or not r[1] or r[2]:bad.append((h,r))
        say('time and part of day both on screen, all 24 hours: '+f,not bad and not pg.errs,bad[:3])
    async def odd():
      for q in('?w=clock&face=zzz','?w=countdown&theme=zzz&mode=zzz','?w=semester&today=garbage','?w=header&h=zzz','?w=nothing'):
        pg=await op(q,800,264);t=await pg.evaluate("document.body.innerText.length+document.querySelectorAll('.s').length");say('odd address '+q,not pg.errs and t>0,pg.errs);await shot(pg,'odd-'+''.join(c for c in q if c.isalnum())[:16])
    async def leave(part=0):
      for q in('countdown','semester','weather','menu','map','music','roulette','units','header&h=goals','header&h=courses','clock','clock&face=cafe','clock&face=station','clock&face=shibuya','clock&face=city','clock&face=orbit','clock&face=blade')[part::3]:
        pg=await op('?w='+q+'&today=2027-03-17&at=10:48:30',900,700);await pg.add_style_tag(content='html,body{height:auto}.s{width:700px!important;height:460px!important}');await pg.mouse.move(850,650);await pg.wait_for_timeout(1700)
        M="[...document.querySelectorAll('.s .fr *')].filter(e=>e.matches('.lbs,.sta,.stb,.hd,.tg,.it,.mrz,.pcz,.psz,.pz2,.ol2,.bmo,.csc,.hic,.xw,.qpad,.rush,.mds,.hp,.fan,.slb,.rays,.mslab,.bill,.pan b,.tp,.clb,.cev,.cst,.cnum,.car,.note,.ex,.cmw,.cside,.rwh,.ubig,.urow,.mrec,.marm')).map(e=>getComputedStyle(e).clipPath+(e.matches('.osgn')?/* orbit's signs sway all the time */'':getComputedStyle(e).transform)+getComputedStyle(e).rotate+getComputedStyle(e).scale+getComputedStyle(e).display).join()"
        a=await pg.evaluate(M);await pg.mouse.move(120,230);await pg.wait_for_timeout(800);h=await pg.evaluate(M);await pg.mouse.move(850,650);await pg.wait_for_timeout(1700);z=await pg.evaluate(M);say('hover on and fully off '+q,h!=a and z==a,'' if h!=a else 'no change on hover')
    async def touch():
      for q in('countdown','weather'):
        pg=await op('?w='+q+'&today=2027-03-17',390,257,has_touch=True,is_mobile=True);sel='.mr' if q=='weather' else '.mini';a=await pg.inner_text('.s');await pg.tap(sel);await pg.wait_for_timeout(800);say('phone tap '+q,await pg.inner_text('.s')!=a);await shot(pg,'t-'+q)
    async def calm(part=0):
      for q in('countdown','semester','weather','menu','map','music','roulette','units','clock','header&h=courses')[part::2]:
        pg=await op('?w='+q,800,527,reduced_motion='reduce');n=await pg.evaluate("document.getAnimations().filter(a=>a.playState==='running').map(a=>(a.animationName||a.transitionProperty||'js')+' '+(a.effect.target.className.baseVal??a.effect.target.className)).join()");s=await pg.evaluate("[...document.querySelectorAll('.s svg')].filter(x=>x.querySelector('animateTransform')&&!x.animationsPaused()).length");say('reduced motion '+q,not n and not s,f'css {n} svg {s}')
    async def cal():
      pg=await op('?w=calendar&today=2027-03-17',880,600);t=lambda:pg.inner_text('.s');a=await t();await pg.hover('.s',position={'x':300,'y':500})
      await pg.keyboard.press('e');await pg.wait_for_timeout(500);c=await t();await pg.keyboard.press('q');await pg.wait_for_timeout(500);d=await t();say('calendar E and Q',a!=c and d==a)
      for _ in range(14):await pg.keyboard.press('e')
      await pg.wait_for_timeout(500);y=await t();await pg.keyboard.press('t');await pg.wait_for_timeout(600);say('calendar crosses a year and T comes back','2028' in y and await t()==a);say('calendar errors',not pg.errs,pg.errs)
    async def gallery():
      pg=await op('',1400,900);await pg.click('text=Page preview');await pg.wait_for_timeout(900);await shot(pg,'preview');say('page preview opens',not pg.errs,pg.errs);await pg.click('text=Red 5');await pg.wait_for_timeout(900);say('theme changes every widget',len(set(await pg.evaluate("[...document.querySelectorAll('.s')].map(s=>getComputedStyle(s).getPropertyValue('--i'))")))==1);await shot(pg,'preview-red')
    async def copy():
      pg=await op('?w=countdown&theme=red&mode=day',800,264);await pg.evaluate(COG);await pg.wait_for_timeout(300);await pg.click('.set .copy');await pg.wait_for_timeout(200);say('copy link gives an answer',bool((await pg.inner_text('.set')).strip()) and not pg.errs,(await pg.inner_text('.msg'))[:120] if await pg.query_selector('.msg') else '');await shot(pg,'copy')
    async def g(f):
      async with sem:
        try:await f()
        except Exception as e:say(f.__name__,False,str(e)[:260].replace('\n',' '))
        finally:
          c=last.pop(asyncio.current_task(),None)
          if c:await c.close()
    def nth(f,k):
      async def run():await f(k)
      run.__name__=f'{f.__name__} {k}';return run
    await asyncio.gather(*map(g,[*(cal,gallery,copy,both,wx,clocks,*[nth(leave,k) for k in range(3)],*[nth(calm,k) for k in range(2)],odd,cd_spam,cd_wrap,cd_bad,cd_none,sem_all,menu_many,touch)][PART[0]-1::PART[1]]));await b.close()
asyncio.run(main())
