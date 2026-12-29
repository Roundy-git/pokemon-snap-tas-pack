# aim plans from r1 to the photo at T=4980 in the simulator (camera of the step before)
import sys; AA=sys.argv; sys.argv=['x','rec_b4.p','b4','0']
from j8 import *; import math,random
import h5tab; Q=h5tab.Q(float(AA[4])); ST=AA[3]; T6=float(AA[4]); r1=pickle_load(ST)[1]; N=4984-r1.t; DC=1
def push(x,y,n,RM=8):
    m=max(abs(x),abs(y)); o=[]
    for i in range(n): k=min(1,(i+1)*RM/max(m,1),(n-i)*RM/max(m,1)); o.append((int(round(x*k)),int(round(y*k))))
    return o
def seq(p,N=N):
    nx,w0,x1,y1,n1,gp,x2,y2,n2=p; S=([(2,0,0)]+[(0,0,0)]*17+[(1,0,0)]+[(0,0,0)]*17)*1+[(0x2000 if 0 else 0,0,0)]*0+[(0x10,0,0)]*nx+[(0x2000,0,0)]*w0+[(0x2000,*q) for q in push(x1,y1,n1)]+[(0x2000,0,0)]*gp+[(0x2000,*q) for q in push(x2,y2,n2)]
    return None if len(S)>N-8 else S+[(0x2000,0,0)]*(N-len(S))
def fly(S):
    q=cpy(r1)
    for u in S[:4982-r1.t]: co.step(q,*u)
    a=np.array([*q.eye,*q.at]); co.step(q,*S[4982-r1.t]); a=-.032*a+1.032*np.array([*q.eye,*q.at]); return a,q
def ev(S,full=False):
    a_,q=fly(S); e=tuple(a_[:3]); at=tuple(a_[3:]); y=math.atan2(at[0]-e[0],at[2]-e[2]); pt=math.atan2(at[1]-e[1],math.hypot(at[0]-e[0],at[2]-e[2])); ty=-1.335+(q.m-.393)*-2.7; d=abs(y-ty)+abs(pt+.012)
    if d>.09: return 5000-4000*d,0,None,(q.m,y,pt)
    s,mt=compose('cave',4,Q,e); r=fast(s,e,at,mt)
    if r.idx!=0 or not r.framed: return 5000-4000*d,0,None,(q.m,y,pt)
    return .6*r.total+.4*(5200+2*val(r.clr[0],r.tot[0])+val(r.clr[1],r.tot[1])+val(r.clr[2],r.tot[2])),r.total,tuple(r.clr[:3]),(q.m,y,pt)
def go(a):
    sd,secs=a; g=random.Random(sd); t0=time.time(); H={}; lo=[8,1,-80,-80,4,2,-40,-40,3]; hi=[46,100,80,80,60,40,40,40,30]
    def f(p): S=seq(p); return (-1e9,0) if S is None else ev(S)
    while time.time()-t0<secs:
        c=max(((f(p),p) for p in ([g.randint(a,b) for a,b in zip(lo,hi)] for _ in range(40))),key=lambda q:q[0][0]); t1=time.time(); per=secs/4
        while time.time()-t1<per and time.time()-t0<secs:
            u=(time.time()-t1)/per; tt=150*(1-u)**3+.4; p=list(c[1])
            for _ in range(g.choice([1,1,2])): i=g.randrange(9); p[i]=max(lo[i],min(hi[i],p[i]+round(g.gauss(0,g.choice([1,2,8])))))
            v=f(p)
            if v[1]>=6570: H[tuple(p)]=v
            if v[0]>=c[0][0] or g.random()<math.exp((v[0]-c[0][0])/tt): c=(v,p)
    return H
if __name__=='__main__':
    t=time.time(); [ev(seq([0,60,30,0,20,10,0,0,5])) for _ in range(20)]; print('ms',(time.time()-t)*50, ev(seq([0,60,30,0,20,10,0,0,5])))
    with Pool(4) as P: X=P.map(go,[(s+int(AA[2]),float(AA[1])) for s in range(4)])
    H={}; [H.update(x) for x in X]; L=sorted(H.items(),key=lambda u:(-u[1][1],-u[1][0])); print(len(L),sum(v[1]>=6580 for k,v in L)); [print(*x) for x in L[:8]]; pickle.dump(L[:3000],open('st/aims_%s.p'%ST+'','wb'))
