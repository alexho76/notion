"""Class names are shared by every widget on the page. This lists names that a rule in one widget's css changes on hover (or animates) while another widget's code also uses them.
   python tools/class_check.py"""
import re,glob,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','w'))
css={};js={}
FAM={'places':'clock','rooms':'clock','dials':'clock','scenes':'clock','city':'clock','cutplace':'cutin'}  # one widget written in four files
for f in sorted(glob.glob('*.css')):
    k=FAM.get(f[3:-4],f[3:-4])
    if f[:2]=='00':continue
    t=re.sub(r'/\*.*?\*/','',open(f,encoding='utf-8').read(),flags=re.S)
    for sel in re.findall(r'([^{}]+)\{[^{}]*\}',t):
        if 'data-w=' in sel or sel.strip().startswith('@'):continue
        for part in sel.split(','):
            last=part.strip().split(' ')[-1]
            one=re.findall(r'\.([A-Za-z][\w-]*)',last)
            for c in one if len(one)==1 else []:css.setdefault(c,set()).add(k)
for f in sorted(glob.glob('*.js')):
    k=FAM.get(f[3:-3],f[3:-3])
    t=re.sub(r'/\*.*?\*/','',open(f,encoding='utf-8').read(),flags=re.S)
    for m in re.findall(r'class="([^"]*)"|class=\\?\'([^\']*)\'|className=\'([^\']*)\'',t):
        for c in re.findall(r'(?<![\w$.{])([A-Za-z][\w-]*)',re.sub(r'\$\{[^}]*\}',' ',' '.join(m))):js.setdefault(c,set()).add(k)
SHARED={'ls','ob','full','it','hd','num','mini','dkb','tg','on','inv','car','ab','go','sel','v2','s'}
bad=0
for c,ws in sorted(css.items()):
    for w in sorted(js.get(c,set())-ws):
        if c in SHARED:continue
        print(f'CLASH .{c}: styled by {", ".join(sorted(ws))}, also used in {w}');bad+=1
    if len(ws)>1 and c not in SHARED:print(f'CLASH .{c}: styled by {", ".join(sorted(ws))}');bad+=1
print('clashes:',bad)
