from look import *
import sys,time
ax=sys.argv[1]; e=Biz('r'+ax,secs=58); t=time.time(); e.step()
for v in (6,8,12,17,20,30,45,60,-8,-17,-30):
    if time.time()-t>50: break
    e.load('/srv/bz/w/PX.State'); e.c={}; y0,p0,_=aimdir(e); r=[]
    for i in range(30):
        e.step('',v if ax=='x' else 0,v if ax=='y' else 0); y,p,_=aimdir(e); r.append(round(1e4*(wrap(y-y0) if ax=='x' else p-p0)))
    print(ax,v,[r[i] for i in (1,2,3,4,5,6,8,10,14,20,25,29)],flush=True)
e.close()
