# every widget: sizes after a reload in Page preview, against a normal load
import asyncio,sys,pathlib
PAGE=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()
from playwright.async_api import async_playwright
Q="[...document.querySelectorAll('.tiles:not(.pgt) .s')].map((s,i)=>{const R=s.getBoundingClientRect(),o={};let n=0;s.querySelectorAll('.fr *').forEach(e=>{if(e.closest('.ci,.set'))return;const t=[...e.childNodes].some(c=>c.nodeType===3&&c.nodeValue.trim());if(!t&&!e.matches('.ab'))return;const h=e instanceof HTMLElement,st=h?e.style:{},k=(n++)+' '+(e.className.baseVal??e.className)+' '+e.textContent.slice(0,14).replace(/[0-9]/g,'#');o[k]=h?[e.offsetWidth,e.offsetHeight,st.fontSize,(st.transform||'').replace(/translate[^)]*\\)/g,'')].join('|'):e.getAttribute('font-size')+'|'+e.getAttribute('textLength')+'|'+(e.getAttribute('transform')||'').slice(0,0)});return[s.dataset.w+' '+(s.dataset.face||'')+i,o]})"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();U=''+PAGE+''
    async def go(hid):
      c=await b.new_context(viewport={'width':1600,'height':775},reduced_motion='reduce');g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
      B=lambda v:g.evaluate("v=>document.querySelector('.vt[data-v='+v+']').click()",v)
      await g.goto(U);await g.wait_for_timeout(1500)
      if hid: await B('p');await g.wait_for_timeout(400);await g.reload();await g.wait_for_timeout(3000);await B('w')
      await g.wait_for_timeout(2500);r=await g.evaluate(Q);await g.screenshot(path=(sys.argv[1] if len(sys.argv)>1 else '.')+f'/hc{int(hid)}.png',full_page=True);await c.close();return r
    a=await go(False);h=await go(True);await b.close()
    bad=0
    for (n,x),(m,y) in zip(a,h):
      d=[(k,x[k],y.get(k)) for k in x if x[k]!=y.get(k)]
      if d: bad+=1;print(n,len(d),d[:3])
    print('widgets',len(a),len(h),'different',bad)
asyncio.run(main())
