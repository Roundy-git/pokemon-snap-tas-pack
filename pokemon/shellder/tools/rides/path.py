from M import *
import math,numpy as np
r=Ram('/tmp/cl/ram2900.bin')
class Path:
    def __init__(s,a):
        s.ty=r.b[a&0x7fffff]; s.n=r.h(a+2); s.k=r.rf(a+4); p=r.w(a+8); s.dur=r.rf(a+12); pp=r.w(a+16); sf=r.w(a+20)
        npt={0:s.n,1:3*s.n-2,2:s.n+2,3:s.n+2}[s.ty]
        s.P=np.array([[r.rf(p+12*i+4*j) for j in range(3)] for i in range(npt)]); s.pp=[r.rf(pp+4*i) for i in range(s.n)]; s.sf=[[r.rf(sf+20*i+4*j) for j in range(5)] for i in range(s.n-1)]
        N=4000; g=[]; L=[]; acc=0
        # arc table per segment
        s.tab=[]
        for c in s.sf:
            x=np.linspace(0,1,401); v=np.sqrt(np.maximum(0,np.polyval(c,x))); cum=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*np.diff(x))]); s.tab.append((x,cum))
    def pos(s,u):
        i=0
        while i<s.n-2 and s.pp[i+1]<u: i+=1
        x,c=s.tab[i]; t=float(np.interp((u-s.pp[i])*s.dur,c,x))
        if s.ty==3:
            q=s.P[i:i+4]; a=s.k; t2=t*t;t3=t2*t; w=[(2*t2-t3-t)*a,(2-a)*t3+(a-3)*t2+1,(a-2)*t3+(3-2*a)*t2+a*t,(t3-t2)*a]
        elif s.ty==2: q=s.P[i:i+4]; w=[(1-t)**3/6,(3*t**3-6*t*t+4)/6,(3*(t*t-t**3+t)+1)/6,t**3/6]
        elif s.ty==1: q=s.P[3*i:3*i+4]; w=[(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3]
        else: q=s.P[i:i+2]; w=[1-t,t]
        return 100*np.dot(w,q)
    def steps(s): return 15*s.dur
    def at(s,k): return s.pos(min(1,k/(15*s.dur)))
PA=[Path(a) for a in(0x80142974,0x80142a8c,0x8014285c,0x80142fa8)]
if __name__=='__main__':
    for p in PA:
        print(p.ty,p.n,'steps',p.steps(),'start',p.P[1 if p.ty>1 else 0]*100)
        for k in range(0,int(p.steps())+1,30): print(k,p.at(k).round(),end=' ')
        print()
