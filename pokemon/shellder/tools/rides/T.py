from B import *
from L import items
def drive(px,py,dy,d,cap=60,mn=7,tol=.004,k=400,ac=12):
    x=max(-cap,min(cap,-dy*k)); v=max(-cap,min(cap,d*k)); x=max(px-ac,min(px+ac,x)); v=max(py-ac,min(py+ac,v))
    if abs(dy)<tol: x=0 if abs(px)<=ac else x
    elif abs(x)<mn: x=math.copysign(mn,-dy)
    if abs(d)<tol: v=0 if abs(py)<=ac else v
    elif abs(v)<mn: v=math.copysign(mn,d)
    return x,v
def mon(g,k): return next((m for m in g.mons() if m['o']==g.ev[k][2]),None)
