"""step the cut-in frame by frame: ci.py out.png header times(comma) [theme mode bg] """
import os,pathlib
B=pathlib.Path(__file__).resolve().parent.parent.as_uri()
import sys,asyncio,io
from PIL import Image
from playwright.async_api import async_playwright
o,hs,ts=sys.argv[1:4];X=dict(a.split('=',1) for a in sys.argv[4:]);cols=int(X.get('cols',2))
async def main():
  R=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    for h in hs.split(','):
      w,H=(1000,171) if h in('todo','courses','schedule') else (660,208)
      if 'w' in X:H=round(H*int(X['w'])/w);w=int(X['w'])
      pg=await b.new_page(viewport={'width':w,'height':H+60});pg.on('pageerror',lambda e:print('ERR',e));await pg.goto(f"{B}/src/live_test.html?w=header&h={h}&theme={X.get('theme','sakura')}&mode={X.get('mode','night')}")
      await pg.add_style_tag(content=f'html,body{{height:auto}}body{{background:{X.get("bg","#191919")}!important}}.s{{height:{H}px!important}}');await pg.wait_for_timeout(700)
      await pg.mouse.move(w*float(X.get('mx',.55)),H*float(X.get('my',.5)));await pg.evaluate("()=>{window.A=document.getAnimations();A.forEach(a=>a.pause())}")
      for t in ts.split(','):
        if t=='x':
          await pg.evaluate("()=>{A.forEach(a=>{if(a instanceof CSSAnimation)a.finish&&a.effect.getTiming().iterations!==Infinity&&a.finish()})}");await pg.mouse.move(5,H+50);await pg.evaluate("()=>{window.A=document.getAnimations();A.forEach(a=>a.pause())}");continue # exit= from here on
        await pg.evaluate("t=>A.forEach(a=>{if(a instanceof CSSAnimation)a.currentTime=t})",int(t));R.append(Image.open(io.BytesIO(await pg.screenshot(clip={'x':0,'y':0,'width':w,'height':H}))).convert('RGB'))
      await pg.close()
    await b.close()
  cw=2000//cols-6;ch=max(round(i.height*cw/i.width) for i in R);S=Image.new('RGB',(2000,-(-len(R)//cols)*(ch+6)),'#555')
  for k,i in enumerate(R):S.paste(i.resize((cw,round(i.height*cw/i.width)),3),((k%cols)*(cw+6),(k//cols)*(ch+6)))
  S.save(o)
asyncio.run(main())
