import sys,os; os.environ['BZAPP']=os.environ.get('BZAPP','/srv/bz/fast'); sys.path[:0]=['/srv/bz','/srv/star']
from biz import Biz
import re,struct
NM={'U':'DPad_U','D':'DPad_D','L':'DPad_L','R':'DPad_R','S':'Start','Z':'Z','B':'B','A':'A','u':'C_Up','d':'C_Down','l':'C_Left','r':None}
def lines(p='/tmp/ref/Input Log.txt'):
    o=[]
    for l in open(p,encoding='utf-8-sig'):
        if l.startswith('|'):
            _,_,v,_=l.rstrip('\r\n').split('|'); x,y,b=v.split(','); k=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']; o.append((' '.join(k[i] for i,c in enumerate(b) if c!='.'),int(x),int(y)))
    return o
INV=pow(0x343FD,-1,1<<32)
def ndraw(a,b,mx=20000):
    n=0
    while a!=b and n<mx: a=(a*0x343FD+0x269EC3)&0xffffffff; n+=1
    return n if n<mx else -1
def nth(s,n):
    for _ in range(n): s=(s*0x343FD+0x269EC3)&0xffffffff
    return s
def stars(e):
    """{(id,beh):dict}, world coordinates"""
    b=e.w(0x80366BAC); d=e.w(b+4); O=[100*e.rf(d+4+4*i) for i in range(3)]; out={}; o=e.w(0x8004A9F4); n=0
    while o>>24==0x80 and n<60:
        n+=1; u=e.w(o+0x58)
        if u>>24==0x80:
            i=e.w(u)
            if i in(120,121):
                t=e.w(e.w(o+0x48)+0x4c); out[i,e.w(u+0x88)]=dict(p=[e.rf(t+8+4*j)+O[j] for j in range(3)],yaw=e.rf(t+0x20),at=e.rf(o+0x4c),anim=e.w(u+0x80),cnt=e.w(u+0x98) ,fl=e.w(o+0x50),pp=0)
        o=e.w(o+4)
    return out
def cart(e):
    b=e.w(0x80366BAC); d=e.w(b+4); O=[100*e.rf(d+4+4*i) for i in range(3)]; c=e.w(0x80382C30); q=[e.rf(c+0x3c+4*i)+O[i%3] for i in range(6)]
    return dict(T=e.w(0x80040CF4),blk=e.w(b),m=e.rf(0x80366BA4),lat=e.rf(0x80366BA8),eye=q[:3],at=q[3:],seed=e.w(0x80040F40),phi=e.rf(0x802D2828),cnt=e.w(0x802D3848),pend=e.w(0x802D39CC),D=e.w(0x80040CF8))
