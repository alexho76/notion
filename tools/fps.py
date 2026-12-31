"""Measure frames per second at rest, with every widget at ~900px wide and full screen (software rendering, so real machines are faster)."""
import asyncio,os,sys
from playwright.async_api import async_playwright
url='file:///'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','src','live_test.html')).replace('\\','/')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    for w,h in((900,None),(1920,1000)):
      for q,a in[z for z in (('calendar',600/880),('countdown',.66),('clock',.66),('clock&face=cafe',.66),('clock&face=station',.66),('clock&face=shibuya',.66),('clock&face=city',.66),('clock&face=orbit',.66),('clock&face=blade',.66),('weather',.66),('map',.68),('music',.33),('roulette',.66),('units',.5),('semester',.33),('menu',1.25),('header&h=courses',.171),('header&h=todo',.171),('header&h=database',.32),('header&h=goals',.32)) if not sys.argv[1:] or z[0] in sys.argv[1:]]:
        W=480 if q=='menu' and not h else w
        pg=await b.new_page(viewport={'width':W,'height':h or round(W*a)});await pg.goto(url+'?w='+q);await pg.wait_for_timeout(700)
        n=await pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>1200?r(n/1.2):requestAnimationFrame(f)};requestAnimationFrame(f)})")
        print(f'{q:18}{W}x{h or round(W*a)}  {n:.0f} fps');await pg.close()
    await b.close()
asyncio.run(main())
