"""Compare the calendar with saved baseline renders. usage: cal_check.py BASELINE_DIR  (cal-<theme>-<mode>.png, plus r1/h1/s1.png one folder up for rest/hover/settings, which use the real date, so retake those on the day)"""
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageChops
H=os.path.dirname(os.path.abspath(__file__));B=sys.argv[1];O=os.path.join(B,'now');os.makedirs(O,exist_ok=True)
J=[(t,m,None,f'cal-{t}-{m}.png') for t in 'sakura purple red vapor mint'.split() for m in('night','day')]+[('sakura','night',a,f) for a,f in((None,'../r1.png'),('hover','../h1.png'),('settings','../s1.png'))]
def go(j):
    t,m,a,f=j;o=os.path.join(O,(a or 'rest')+'-'+os.path.basename(f))
    r=subprocess.run([sys.executable,H+'/render.py','calendar',t,m,o]+([a] if a else [])+([] if f[0]=='.' else ['today=2027-03-17']),capture_output=True,text=True,env={**os.environ,'BUILD_DIR':os.path.join(H,'..','src')})
    A,C=Image.open(os.path.join(B,f)).convert('RGB'),Image.open(o).convert('RGB')
    if A.size!=C.size:return f'{f} size {A.size} {C.size}'
    d=ImageChops.difference(A,C).convert('L').point(lambda v:255 if v>40 else 0);return f'{f:26}{a or "rest":9}{100*d.histogram()[255]/(A.size[0]*A.size[1]):.2f}% changed  {r.stdout.strip()}'
with ThreadPoolExecutor(4) as x:
    for l in x.map(go,J):print(l)
