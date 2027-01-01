# Countdown with a long name, loaded while hidden, against loaded in view
import asyncio,sys,pathlib
PAGE=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()
from playwright.async_api import async_playwright
Q="[...document.querySelectorAll('.cev b,.cst span')].map(e=>[e.textContent.slice(0,40),e.style.fontSize,e.style.transform,e.offsetWidth])"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for hid in(0,1):
      g=await b.new_page(viewport={'width':600,'height':396});g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
      if hid: await g.add_init_script("new MutationObserver((m,o)=>{if(document.body){document.body.style.display='none';o.disconnect()}}).observe(document,{childList:true,subtree:true})")
      await g.goto(''+PAGE+'?w=countdown&list='+'2027-06-20%20Engineering%20design%20final%20presentation%20and%20report');await g.wait_for_timeout(1500)
      if hid: print('hidden:',await g.evaluate(Q));await g.evaluate("document.body.style.display=''");await g.wait_for_timeout(800)
      print('shown' if hid else 'normal',await g.evaluate(Q));await g.close()
    await b.close()
asyncio.run(main())
