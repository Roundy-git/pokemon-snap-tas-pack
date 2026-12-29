import sys,pickle,json,math,time; sys.path[:0]=['/mnt/project-files/bizhawk','/tmp/w/emu']
from biz import *; from c2 import pokes
M=0x80366BA4
def st(e):
    w=e.w(M+8); bi=e.w(w) if w>>24==0x80 else -1; c=e.w(0x80382C30)
    return dict(T=e.w(0x80040CF4),p=bi+e.rf(M),lat=e.rf(M+4),eye=[e.rf(c+0x3c+4*i) for i in range(3)],at=[e.rf(c+0x48+4*i) for i in range(3)])
def jx(e): return [(p['id'],p['t'],round(p['P'][1],1),p['ud'][32]&0xfffff,p['flags']&1) for p in pokes(e) if p['id'] in(124,144,601)]
def view(S): d=[S['at'][i]-S['eye'][i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20)))
def ride(e,ev,Tend,Z=None,stick=None,saves={},jl=1,every=2,log=None):
    """ev: [(T,btn)] pressed 3 frames when tick>=T. returns log rows"""
    ev=sorted(ev); hold=0; b=''; L=[]; n=0; lastT=-1
    while True:
        T=e.w(0x80040CF4)
        if T>=Tend: return L
        for k in list(saves):
            if T>=k: e.save(saves.pop(k))
        if hold==0 and ev and T>=ev[0][0]: b=ev.pop(0)[1]; hold=3
        btn=b if hold>0 else ''; hold=max(0,hold-1)
        x=y=0
        if Z and T>=Z: btn=(btn+' Z').strip()
        if stick: x,y=stick(T)
        e.step(btn,x,y); n+=1
        if n%every==0:
            S=st(e); 
            if S['T']!=lastT: S['j']=jx(e) if jl else None; L.append(S); lastT=S['T']
