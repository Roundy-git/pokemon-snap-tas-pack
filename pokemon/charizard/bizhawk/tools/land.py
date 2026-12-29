from bb import *
import struct,numpy as np
TX,TY=0.0003125*180/math.pi,0.0001875*180/math.pi
def split(tot,n,cap=40):
    """n input values, |v|>=7 or 0, smooth, summing to tot"""
    tot=int(round(tot)); s=1 if tot>=0 else -1; a=abs(tot)
    if a==0: return [0]*n
    if a<16: v=[0]*n; v[n//3]=s*(a+12); v[n//3+4]=-s*12; return v
    m=min(n,max(1,a//9),); 
    while True:
        w=np.sin((np.arange(m)+.5)/m*np.pi); q=np.floor(w/w.sum()*a).astype(int); q[q<7]=0; d=a-q.sum(); q[np.argsort(-w)[:1]]+=0
        i=0; o=np.argsort(-w)
        while d>0: q[o[i%max(1,m//2)]]+=1 if q[o[i%max(1,m//2)]]>=7 else 7; d=a-q.sum(); i+=1
        if d<0: q[o[0]]+=d
        if q.max()<=cap or m>=n: break
        m+=1
    off=(n-m)//2; v=[0]*n; v[off:off+m]=[int(s*z) for z in q]; return v
def pview(p):
    E=struct.unpack('>3f',p[8:20]); A=struct.unpack('>3f',p[20:32]); d=[A[i]-E[i] for i in range(3)]; return E,math.degrees(math.atan2(d[0],d[2])),math.degrees(math.asin(d[1]/math.sqrt(sum(x*x for x in d))))
class Land:
    def __init__(s,tag,run): s.e=BB(tag); menu(s.e); s.run=run; s.G=pickle.load(open('/srv/bz/w/fl_%s.log'%run,'rb')); s.n0=len(s.G)
    def go(s,nA,ux=0,uy=0,shot=None):
        e=s.e; e.load('/srv/bz/w/fl_%s.st'%s.run); e.log=list(s.G); e.n=s.n0; N=nA-s.n0-4; X=split(ux,N); Y=split(uy,N)
        for i in range(nA-s.n0):
            e.step('Z',X[i] if i<N else 0,Y[i] if i<N else 0)
        for _ in range(3): e.step('Z A')
        for _ in range(8): e.step('Z')
        p=e.rd(0x800B0598,0x3a0); E,y,q=pview(p); t=struct.unpack('>f',p[0x24:0x28])[0]; return p,E,y,q,t,list(e.log),(X,Y)
