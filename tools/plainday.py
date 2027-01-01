"""City must look the same on every date: old special days against an ordinary Friday. Compares the screen channel, its words, the window message and what is on show."""
import asyncio,pathlib
from playwright.async_api import async_playwright
U=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()
D=['2027-03-12','2027-01-01','2027-02-14','2027-02-19','2026-10-31','2026-12-24','2026-12-25','2026-12-31']
J="()=>{const s=document.querySelector('.s'),v=e=>getComputedStyle(e).display!=='none';return JSON.stringify([[...s.querySelectorAll('.xch')].filter(v).map(e=>e.dataset.c+':'+e.textContent.trim().replace(/[0-9]+/g,'#')),/new year|christmas|valentine|birthday|treasure|boo!/i.test(s.textContent)])}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();bad=0
    for h in('15:40','21:40'):
      ref=None
      for d in D:
        g=await b.new_page(viewport={'width':600,'height':396});g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
        await g.goto(f'{U}?w=clock&face=city&at={h}&today={d}');await g.wait_for_timeout(1500);r=await g.evaluate(J);await g.close()
        ref=ref or r;ok=r==ref and 'true' not in r;bad+=not ok;print('PASS' if ok else 'FAIL','plain day',h,d,'' if ok else r)
    print('bad',bad);await b.close()
asyncio.run(main())
