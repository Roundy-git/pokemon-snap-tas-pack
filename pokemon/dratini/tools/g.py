import sys,pickle,math,time; sys.path[:0]=['/srv/me','/mnt/project-files/bizhawk','/tmp/w/emu']
from biz import *; from c2 import pokes
import struct
M=0x80366BA4
def st(e):
    w=e.w(M+8); bi=e.w(w) if w>>24==0x80 else -1; c=e.w(0x80382C30)
    ok=c>>24==0x80
    return dict(T=e.w(0x80040CF4),dr=e.w(0x80040CF8),p=bi+e.rf(M),lat=e.rf(M+4),bi=bi,eye=[e.rf(c+0x3c+4*i) for i in range(3)] if ok else None,at=[e.rf(c+0x48+4*i) for i in range(3)] if ok else None,g=e.w(0x802D2980) )
def menu(e):
    for f in range(120):
        y=-100 if any(s<=f<s+4 for s in(6,26,46,66,86)) else 0
        e.step('A' if f in(110,111,118,119) else '',0,y)
    for f in range(120,300): e.step('A' if f>=230 and f<290 and f%8<2 else '')
def view(S): d=[S['at'][i]-S['eye'][i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20)))
def full(e):
    S=st(e); S['seed']=e.w(0x80040F40); S['f']=e.n
    S['v']=view(S); S['dr']=[(p['obj'],round(p['t'],2),[round(x,1) for x in p['P']],round(p['Y'],3),p['ud'][32]&0xfffff if 0 else p['flags']) for p in pokes(e) if p['id']==147]; S['oth']=[(p['id'],[round(x) for x in p['P']]) for p in pokes(e) if p['id'] in(118,129)and p['P']]
    return S
def items(e):
    r=[]
    for l in range(0,1): pass
    return r
def play(e,inp,every=2,stop=None):
    L=[]
    for i,(b,x,y) in enumerate(inp):
        e.step(b,x,y)
        if i%every==0:
            S=full(e); S['i']=i; L.append(S)
            if stop and stop(S): break
    return L
def P(*seg):
    """seg: (n,btn,x,y)"""
    o=[]
    for s in seg: s=tuple(s)+('',0,0)[len(s)-1:]; o+= [(s[1],s[2],s[3])]*s[0]
    return o
