"""Render a widget to PNG so you can LOOK at it before reporting a change.
Usage (from handoff/build after running gen.py, with `npm i` done for fonts):
  python ../tools/render.py calendar sakura night out.png            # rest state
  python ../tools/render.py calendar sakura night out.png hover      # after hovering the widget (animations settled)
  python ../tools/render.py calendar sakura night out.png settings   # settings cog open
Extra args: today=2027-03-17  size=1100x760
Needs: pip install playwright && playwright install chromium
"""
import sys, os, asyncio
from playwright.async_api import async_playwright
a=sys.argv[1:]
w,theme,mode,out=a[0],a[1],a[2],a[3]
opt={x.split('=')[0]:x.split('=')[1] for x in a[4:] if '=' in x}
act=[x for x in a[4:] if '=' not in x]
W,Hh=map(int,opt.get('size','1100x760').split('x'))
here=os.path.join(os.environ.get('BUILD_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','build'),'live_test.html')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files']); pg=await b.new_page(viewport={'width':W+200,'height':Hh+120})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        q=f'?w={w}&theme={theme}&mode={mode}'+(f"&today={opt['today']}" if 'today' in opt else '')
        await pg.goto('file:///'+os.path.abspath(here).replace('\\','/')+q); await pg.wait_for_timeout(1500)
        # make the widget a fixed W x H box with empty page around it, so the mouse can really be OFF the widget (true rest state)
        await pg.add_style_tag(content=f"html,body{{height:auto}}.s{{width:{W}px!important;height:{Hh}px!important}}")
        await pg.mouse.move(W+150,Hh+80); await pg.wait_for_timeout(700)
        if 'hover' in act:
            await pg.hover('.s',position={'x':100,'y':100}); await pg.wait_for_timeout(1500)
        elif 'settings' in act:
            await pg.evaluate("document.querySelector('.cog').click()"); await pg.wait_for_timeout(800)
        else:
            await pg.wait_for_timeout(600)
        await pg.screenshot(path=out,clip={'x':0,'y':0,'width':W,'height':Hh}); print('page errors:',errs); await b.close()
asyncio.run(main())
