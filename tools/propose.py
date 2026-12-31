"""The plan page outside the repo folder shows the real build: widget.html is a copy of index.html, so the two can never differ again."""
import os,shutil
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'..','..','dashboard-plan','time-of-day');os.makedirs(O,exist_ok=True)
shutil.copyfile(os.path.join(H,'..','index.html'),os.path.join(O,'widget.html'));print('plan page = live build')
