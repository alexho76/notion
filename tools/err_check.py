"""Load every widget (and the gallery) and print page/console errors. Prints nothing when clean."""
import asyncio,os
from playwright.async_api import async_playwright
url='file:///'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','src','live_test.html')).replace('\\','/')
Q=['']+['?w='+x for x in 'calendar countdown semester weather menu map music roulette units tasks courses stats focus month'.split()]+['?w=clock&face='+x for x in 'moment cafe station shibuya city orbit blade'.split()]+['?w=header&h='+x for x in 'courses schedule goals database reminders todo'.split()]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']);s=asyncio.Semaphore(6)
    async def one(q):
      async with s:
        pg=await b.new_page();pg.on('pageerror',lambda e:print('ERR',q,e))
        # a file:// page may not fetch the .txt files; that is expected and has a fallback
        pg.on('console',lambda m:m.type=='error' and 'ERR_FAILED' not in m.text and 'CORS' not in m.text and 'Failed to load' not in m.text and print('CONSOLE',q,m.text))
        await pg.goto(url+q);await pg.wait_for_timeout(700)
        for c in await pg.query_selector_all('.cog'):
          await c.evaluate('c=>{c.click();c.click()}')
        await pg.wait_for_timeout(200);await pg.close()
    await asyncio.gather(*map(one,Q));await b.close()
asyncio.run(main())
