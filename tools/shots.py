"""Fast contact sheets: one browser, many pages at once.
  python tools/shots.py countdown themes out.png            10 theme/mode combinations at rest
  python tools/shots.py countdown sizes out.png             ~300, 480, 1000 wide and full screen 2560x1235, rest over hover
  python tools/shots.py countdown states out.png            rest / hover / settings, night and day
  python tools/shots.py countdown frames out.png            8 frames through the hover, stepped from real time
extra args go in the address, e.g. today=2027-03-17 at=15:30:00 face=city. A size=WxH sets the box."""
import sys,os,asyncio,io,time
from PIL import Image
from playwright.async_api import async_playwright
w,kind,out=sys.argv[1:4];X=dict(a.split('=',1) for a in sys.argv[4:])
AS={'countdown':(440,290),'clock':(440,290),'weather':(440,290),'roulette':(440,290),'semester':(880,290),'units':(1000,450),'quote':(880,290),'menu':(480,600),'calendar':(880,600),'header':(1556,300)}[w]
if w=='header' and X.get('h') in('database','reminders','goals'):AS=(880,300)
def at(W):return W,round(W*AS[1]/AS[0])
base=at(720 if AS[0]<500 else 1000)
if w=='menu':base=(480,600)
if 'size' in X:base=tuple(map(int,X.pop('size').split('x')))
url='file:///'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','src','live_test.html')).replace('\\','/')
STUB=X.pop('stub','');CLICK=X.pop('click','');NC=int(X.pop('n','1'));OVER=X.pop('over','')
T='sakura purple red vapor mint'.split()
jobs=[]
if kind=='themes':jobs=[(t,m,'rest',base) for m in('night','day') for t in T];cols=5
if kind=='hovers':jobs=[(t,m,'hover',base) for m in('night','day') for t in T];cols=5
if kind=='settings':jobs=[(t,m,'settings',base) for m in('night','day') for t in T];cols=5
if kind=='states':jobs=[(t,m,a,base) for t,m in(('sakura','night'),('red','day')) for a in('rest','hover','settings')];cols=3
if kind=='sizes':jobs=[('sakura','night',a,z) for a in('rest','hover','settings') for z in(at(300),at(480),at(1000),(2560,1235))];cols=4
if kind=='frames':jobs=[('sakura','night','frames',base)];cols=4
if kind=='one':jobs=[(X.pop('t','sakura'),X.pop('m','night'),X.pop('a','rest'),base)];cols=1
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']);sem=asyncio.Semaphore(4)
    async def shot(j):
      t,m,a,(W,H)=j
      async with sem:
        c=await b.new_context(viewport={'width':W+200,'height':H+120});pg=await c.new_page();pg.set_default_timeout(5000)
        pg.on('pageerror',lambda e:print('ERR',j,e))
        if w=='weather':
          async def r(route):
            if STUB=='fail':await route.abort()
            else:await route.fulfill(path=os.path.join(os.path.dirname(__file__),'weather-'+(STUB or 'rain')+'.json'),content_type='application/json')
          await pg.route('**/api.open-meteo.com/**',r)
        await pg.goto(url+f'?w={w}&theme={t}&mode={m}'+''.join(f'&{k}={v}' for k,v in X.items()))
        await pg.add_style_tag(content=f'html,body{{height:auto}}.s{{width:{W}px!important;height:{H}px!important}}')
        await pg.mouse.move(W+150,H+80);await pg.wait_for_timeout(900)
        if await pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').length")<1:print('FONTS MISSING')
        clip={'x':0,'y':0,'width':W,'height':H};R=[]
        for _ in range(NC if CLICK else 0):await pg.click(CLICK);await pg.wait_for_timeout(500)
        if CLICK:await pg.mouse.move(W+150,H+80);await pg.wait_for_timeout(600)
        if OVER:await pg.hover(OVER);await pg.wait_for_timeout(700)
        if a=='hover':await pg.mouse.move(W*.04,H*.96);await pg.wait_for_timeout(1000)
        if a=='settings':await pg.evaluate("document.querySelector('.cog').click()");await pg.wait_for_timeout(500)
        if a=='frames':
          # freeze: every css animation is stepped by hand so each picture is an exact moment
          await pg.mouse.move(W*.04,H*.96);await pg.evaluate("()=>{window.A=document.getAnimations();A.forEach(a=>a.pause())}")
          for ms in(0,80,160,240,320,400,480,700):
            await pg.evaluate("ms=>A.forEach(a=>{if(a instanceof CSSTransition)a.currentTime=ms})",ms);R.append(await pg.screenshot(clip=clip))
        else:R.append(await pg.screenshot(clip=clip))
        await c.close();return R
    res=[x for r in await asyncio.gather(*map(shot,jobs)) for x in r];await b.close()
  ims=[Image.open(io.BytesIO(x)).convert('RGB') for x in res]
  if kind=='one':ims[0].save(out);return
  cw=2000//cols-6;ch=max(round(i.height*min(cw/i.width,560/i.height)) for i in ims);rows=-(-len(ims)//cols)
  S=Image.new('RGB',(2000,rows*(ch+6)),'#555')
  for k,i in enumerate(ims):
    z=min(cw/i.width,ch/i.height);z=min(z,1) if kind=='sizes' else z;S.paste(i.resize((round(i.width*z),round(i.height*z))),((k%cols)*(cw+6),(k//cols)*(ch+6)))
  S.save(out)
t0=time.time();asyncio.run(main());print('ok',round(time.time()-t0,1),'s')
