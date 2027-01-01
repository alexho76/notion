"""Page preview: flip through the pretend times with every clock face. Argument: a folder for pictures (optional)."""
import asyncio,pathlib,sys
from playwright.async_api import async_playwright
U=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri();D=sys.argv[1] if len(sys.argv)>1 else None
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();g=await b.new_page(viewport={'width':1600,'height':775});E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]))
    await g.goto(U);await g.wait_for_timeout(1000);await g.click('.vt[data-v=p]');await g.wait_for_timeout(1200);bad=0
    lab=lambda:g.inner_text('.ptm b');T="[...document.querySelectorAll('.pgt #sec-clock .s .fr')].map(e=>e.textContent).join()"
    def say(n,ok,x=''):
      nonlocal bad;bad+=not ok;print('PASS' if ok else 'FAIL','preview',n,x)
    say('starts at now',await lab()=='Time: now',await lab());L=[]
    for i in range(9):
      await g.click('.ptm .kc[aria-label^=Later]');await g.wait_for_timeout(1100);L.append(await lab())
      say('hour on the clock',i==8 or await g.evaluate("now().h")==[6,9,12,15,18,21,23,1][i],L[-1])
      if D:await (await g.query_selector('#sec-clock')).screenshot(path=f'{D}/pt{i}.png')
    say('back round to now',L[-1]=='Time: now' and await g.evaluate('FAKE===null'))
    for _ in range(5):await g.click('.ptm .kc[aria-label^=Later]')
    a=await g.evaluate('now().x');await g.wait_for_timeout(2100);z=await g.evaluate('now().x');say('seconds run',z-a in(2,3),(a,z))
    for i in range(7):
      await g.click('#sec-clock .kc[aria-label^=Next]');await g.wait_for_timeout(500);say('time stays with the next face',await g.evaluate('now().h')==18,await g.inner_text('#sec-clock .fc b'))
    await g.click('#sec-clock .kc[aria-label^=Next]');n=await g.inner_text('#sec-clock .fc b')
    await g.reload();await g.wait_for_timeout(1800);say('remembered after a reload',await g.inner_text('#sec-clock .fc b')==n and '6:30 pm' in await lab(),n+' / '+await lab())
    await g.click('.vt[data-v=w]');await g.wait_for_timeout(300);say('other tab has the real time',await g.evaluate('FAKE===null'))
    await g.click('.vt[data-v=p]');await g.wait_for_timeout(300);say('and back',await g.evaluate('now().h')==18);await g.click('.ptm .k');await g.wait_for_timeout(300);say('NOW button',await lab()=='Time: now' and await g.evaluate('FAKE===null'))
    say('no errors',not E,E[:2]);print('bad',bad);await b.close()
asyncio.run(main())
