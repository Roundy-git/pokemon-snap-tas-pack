# aim search on real BizHawk records
import os; os.environ.update(ARP_SKIP='1',NOPAR='1',NOVI='1',RSPF='1')
import sys; sys.path[:0]=['/srv/lp','/tmp/w/emu']
from oracle import *; import pickle,struct,math,random,time,glob
SD,LIM=int(sys.argv[1]),float(sys.argv[2]); rnd=random.Random(SD); T0=time.time()
def mod(rec,y,p): E=struct.unpack('>3f',rec[8:20]); at=(E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y)); return rec[:20]+struct.pack('>3f',*at)+rec[32:]
def S(c,t): return (200+800*(min(c,768)-4)/764)*min(1,c/t) if c>=4 and t>0 else 0
def lapt(p): return [struct.unpack('>f',p[0x24+24*i:0x28+24*i])[0] for i in range(12) if struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19==131]
REC={}
for f in sorted(glob.glob('/srv/lp/rt2_t[0-9].p')):
    for (s0,n,d),L in pickle.load(open(f,'rb')).items():
        for j,p in enumerate(L):
            t=lapt(p)
            if t and 97.5<=t[0]<=103: REC[(s0,n,d,j)]=p
# unique by eye+t
U={}; 
for k,p in REC.items(): U.setdefault((p[8:20],tuple(lapt(p))),k)
KS=sorted(U.values()); 
def idx(p): return [i for i in range(12) if struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19==131]
def fy(k): p=REC[k]; E=struct.unpack('>3f',p[8:20]); i=idx(p); v=[struct.unpack('>5f',p[0x24+24*j:0x38+24*j]) for j in i]; return [math.atan2(q[1]-E[0],q[3]-E[2]) for q in v]
def base(rec): v=struct.unpack('>6f',rec[8:32]); d=[v[3+i]-v[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
BS={k:base(REC[k]) for k in KS}; UY,UP=.0003125,.0001875
def snap(q):
    k,a,b=q; y0=FY[k][0]; Y,P=BS[k]; return (k,Y+round((y0+a-Y)/UY)*UY-y0,P+round((b-P)/UP)*UP)
if __name__=='__main__':
    print(len(REC),len(KS)); print([(k,[round(x,1) for x in lapt(REC[k])]) for k in KS[:3]]); FY={k:fy(k) for k in KS}
    print(FY[KS[0]])
    def rq():
        k=rnd.choice(KS); y0=FY[k][0]; o=max(a-y0 for a in FY[k]); return (k,rnd.uniform(-.292,FY[k][2]-y0+.112),rnd.uniform(-.09,.09))
    def ev(Q):
        out=[]; Q=list({snap(q) for q in Q})
        for q,r in zip(Q,prun([mod(REC[q[0]],FY[q[0]][0]+q[1],q[2]) for q in Q],n=4)):
            ii=idx(REC[q[0]]); c=[r['clr'][i] for i in ii]; t=[r['tot'][i] for i in ii]; v=2000+2*S(c[2],t[2])+S(c[0],t[0])+S(c[1],t[1]) if r['score']>3000 else 0
            out.append((max(v,r['score']-4 if v else 0),r['score'],q,r['same'],c,t))
        return out
    pop=[]; hall=[]; g=0; I=int(sys.argv[3]) if len(sys.argv)>3 else 14
    while time.time()-T0<LIM:
        s=g%I
        if s==0:
            if pop: print('island',round(pop[0][0]),max(p[1] for p in pop),max(pop,key=lambda p:p[1])[2:],round(time.time()-T0),flush=True)
            pop=ev([rq() for _ in range(3500)])
        else:
            Q=[]
            for _ in range(900):
                k,a,b=rnd.choice(pop[:(120 if s<5 else 40 if s<9 else 20)])[2]; w=rnd.choice([.008,.003,.001,.0005]) if s<5 else rnd.choice([.002,.0008,.0004])
                if rnd.random()<.25: k2=rnd.choice(KS); a+=0; k=k2
                Q.append((k,a+rnd.gauss(0,w),b+rnd.gauss(0,w)))
            pop+=ev(Q)
        pop.sort(key=lambda x:-x[0]); pop=pop[:800]; g+=1; hall+=pop[:60]; hall=sorted(set((h[0],h[1],h[2],h[3],tuple(h[4]),tuple(h[5])) for h in hall),key=lambda h:-h[0])[:600]
        pickle.dump(hall,open('/srv/lp/act_%d.p'%SD,'wb'))
