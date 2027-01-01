"""Headers stand on a see-through page, so nothing may touch the edge at rest. Looks at the outermost pixels over many moments; on hover only at the top and bottom, because the tear runs off both sides."""
import asyncio,io,pathlib,sys
from playwright.async_api import async_playwright
from PIL import Image
U=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri();LIM=10
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();sem=asyncio.Semaphore(2);bad=0
    async def go(h,W,H):
      nonlocal bad
      async with sem:
        g=await b.new_page(viewport={'width':W,'height':H});await g.goto(f'{U}?w=header&h={h}');await g.add_style_tag(content='html,body{background:transparent!important}:root{--page:transparent!important}.cog{visibility:hidden!important}');await g.wait_for_timeout(1500)
        for mode in('rest','hover'):
          if mode=='hover':await g.mouse.move(W*.6,H*.5);await g.wait_for_timeout(400)
          M={}
          for i in range(14 if mode=='rest' else 6):
            # jump every animation to another moment
            await g.evaluate("t=>document.getAnimations().forEach(a=>{try{if(a.effect.getTiming().iterations===Infinity)a.currentTime=t}catch(e){}})",3000+i*1370 if mode=='rest' else 3000+i*700)
            a=Image.open(io.BytesIO(await g.screenshot(omit_background=True))).getchannel('A')
            S={'top':(0,0,W,1),'bottom':(0,H-1,W,H)}
            if mode=='rest':S.update(left=(0,0,1,H),right=(W-1,0,W,H))
            for k,x in S.items():
              q=a.crop(x);m=q.getextrema()[1]
              if m>M.get(k,(0,0))[0]:
                d=list(q.tobytes());M[k]=(m,d.index(m))
          w={k:v for k,v in M.items() if v[0]>LIM};bad+=bool(w);print('FAIL' if w else 'PASS','edge',h,f'{W}x{H}',mode,w or '')
        await g.close()
    J=[(h,1167,225) for h in('todo','schedule','courses')]+[(h,880,300) for h in('database','reminders','goals')]
    if len(sys.argv)<2:J+=[('schedule',900,154),('goals',378,129),('database',700,221)]
    await asyncio.gather(*(go(*j) for j in J));print('bad',bad);await b.close()
asyncio.run(main())
