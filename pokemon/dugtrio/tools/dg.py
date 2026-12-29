import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *; import math,random,numpy as np
from scipy.interpolate import CubicSpline
B0=sv[0x3f20:0x42c0]; B0=B0[:0x1a0]+(b'\xff'+b'\0'*15)*32
for i in(1,2): B0=setpk(B0,i,y=-3000.)
B0=B0[:0x68]+struct.pack('>I',(-1&0xffffffff))*0+B0[0x68:]
DUG=(0,4,5)  # A,B,C
L=pickle.load(open('/tmp/w/map2.p','rb')); C={}
for f,k,m,e,_ in L:
    if f<20: continue
    mt=k+m[0]; z=e[2]+(4000 if k==4 else 0); c=round(m[1],2)
    if k in(3,4): C.setdefault(c,{})[round(mt,6)]=(e[0],e[1],z,m[6])
CS={}
for c,d in C.items():
    ks=sorted(d); 
    if len(ks)>20: CS[c]=(CubicSpline(ks,[d[q] for q in ks]))
CK=sorted(CS)
def eye(mt,cp):
    cp=max(0,min(1,cp))
    for a,b in zip(CK,CK[1:]):
        if cp<=b: w=(cp-a)/(b-a); p=CS[a](mt)*(1-w)+CS[b](mt)*w; return p
def photo(mt,cp,yaw,pit,an,t):
    E=eye(mt,cp)[:3]; at=(E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw))
    p=setf(B0,8,*E,*at)
    for i in DUG:
        o=0x20+24*i; p=p[:o]+struct.pack('>If',(51<<19)|(an<<13)|({0:0,1:37,3:158}[an]),t)+p[o+8:]
    return p
def val(r):
    """smooth score using the game's rules (pose from game score)"""
    f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
    c=[r['clr'][i] for i in (0,3,4)]; t=[r['tot'][i] for i in(0,3,4)]
    s=[1000*f(a)*min(1,a/b) if b else 0 for a,b in zip(c,t)]
    m=max(s); return (2*m+2000+sum(s)-m if r['score']>3000 else r['score']),s
def ev(ps,n=4): return prun([photo(*p) for p in ps],n=n)
