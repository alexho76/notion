# are the titles still fitted after the gallery was hidden, in the ways a person can cause it
import asyncio,sys,pathlib
PAGE=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()
from playwright.async_api import async_playwright
Q="[...document.querySelectorAll('.s .fr .ab[data-m]')].filter(e=>e.offsetWidth).map(e=>{const k=Math.min(+(e.dataset.x||1),+e.dataset.m/e.scrollWidth),c=+((e.style.transform.match(/scale\\(([\\d.]+)/)||[0,1])[1]);return[e.textContent.slice(0,10),+c.toFixed(3),+k.toFixed(3)]}).filter(a=>Math.abs(a[1]-a[2])>.01)"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();g=await b.new_page(viewport={'width':1600,'height':775},device_scale_factor=1.25);g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
    U=''+PAGE+''
    async def chk(n):
      w=await g.evaluate(Q);print(n,'| wrong fits',len(w),w[:6])
    B=lambda t:g.evaluate("t=>{const e=[...document.querySelectorAll('button,a')].find(e=>e.textContent.replace(/\\s+/g,' ').trim().toLowerCase()===t);if(!e)return console.log('no '+t);e.click()}",t)
    await g.goto(U);await g.wait_for_timeout(1800);await chk('open')
    await B('page preview');await g.wait_for_timeout(2500);await B('widgets');await g.wait_for_timeout(700);await chk('preview and back')
    await g.screenshot(path=(sys.argv[1] if len(sys.argv)>1 else '.')+'/hf1.png')
    await B('page preview');await g.wait_for_timeout(500);await B('red 5');await g.wait_for_timeout(600);await B('widgets');await g.wait_for_timeout(700);await chk('theme changed in preview');await B('violet sakura')
    await B('page preview');await g.wait_for_timeout(500);await g.reload();await g.wait_for_timeout(2500);await B('widgets');await g.wait_for_timeout(700);await chk('reload in preview, then back')
    await g.evaluate("document.body.style.display='none'");await g.evaluate("document.fonts.dispatchEvent(new Event('loadingdone'))");await g.wait_for_timeout(200);await g.evaluate("document.body.style.display=''");await g.wait_for_timeout(500);await chk('font arrives while hidden')
    await b.close()
asyncio.run(main())
