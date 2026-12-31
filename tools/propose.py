"""Build the Time of day PROPOSAL outside the repo folder: the finished index.html plus the drawings in src/proposals. The live widget is not touched."""
import os,glob
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..');OUT=os.path.join(R,'..','dashboard-plan','time-of-day');os.makedirs(OUT,exist_ok=True)
h=open(os.path.join(R,'index.html'),encoding='utf-8').read();K=' /* 1. TIME OF DAY. Hover:';assert h.count(K)==1
j=''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(R,'src','proposals','*.js')))).replace('DAYON[','ON[')
open(os.path.join(OUT,'widget.html'),'w',encoding='utf-8',newline='\n').write(h.replace(K,j+K));print('ok')
