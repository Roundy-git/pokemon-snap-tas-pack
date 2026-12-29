import sys
from jp import *
from score import prun
import glob
# game's scorer inside the loop. population of full rides; children = small changes of the end (or of the ride), filtered by the simulator
HS=[('full_4.p',0),('full_4.p',1),('full_1.p',0),('full_2.p',0),('full_3.p',0),('full_4.p',2),('full_2.p',1)]; H={h:head_of(*h) for h in HS}
def gv(q):
    c,t=q['clr'],q['tot']; v=q['score']
    return v if v<4400 else v+.35*(sum(min(1,c[k]/max(1,t[k]))*(200+1.047*(c[k]-4)) for k in range(3))-1000)+.25*(c[3]-820)
def make(k,p):
    r=reach(H,*k)
    if not r: return None
    P,n=r; 
    if p[0]>n-10: return None
    Q=tailz(P,n,p); 
    if not endok(Q,lt(P)): return None
    s_,m,e=pscene(Q); return fast(s_,e,np.array(Q.z.at[:],np.float32),m).total,Q.log
pop=[]; 
for f in sys.argv[3].split(','):
    for w in (pickle.load(open(f,'rb')) if os.path.exists(f) else []):
        if len(w)==4: pop.append((w[0]+0.,w[1][1:5],w[1][5],w[0],w[1][6]))
        else: pop.append(w)
pop.sort(key=lambda p:-p[0]); u={}
for p in pop: u.setdefault((p[1][0],p[1][1][0]//3,p[1][2][1]//3),p)
pop=sorted(u.values(),key=lambda p:-p[0])[seed%2::2][:10] if len(u)>16 else pop[:16]; NG=int(os.environ.get('NG','130')); g=0
while time.time()-t0<LIM:
    C=[]; T=time.time(); seen=set()
    while len(C)<NG and time.time()-T<16:
        b=pop[min(len(pop)-1,int(rng.expovariate(.35)))]; k=[list(b[1][1]),list(b[1][2]),list(b[1][3])]; p=list(b[2])
        if rng.random()<.45:
            for _ in range(rng.choice([1,2])):
                j=rng.randrange(3); s=rng.choice([-3,-2,-1,1,2,3])
                if j==0: i=rng.choice([0,2,4]); k[0][i]=max(0,min(70,k[0][i]+s))
                elif j==1: i=rng.randrange(4); k[1][i]=max(0 if i<3 else 34,min([60,60,170,40][i],k[1][i]+s))
                else: i=rng.randrange(2); k[2][i]=max(-72,min(72,k[2][i]+s))
        for _ in range(rng.choice([1,2,3])):
            i=rng.randrange(6); p[i]+=rng.choice([-10,-5,-2,-1,1,2,5,10]) if i else rng.choice([-1,1]); p[i]=max(-72 if 0<i<5 else 0,min(72,p[i]))
        kk=(b[1][0],tuple(k[0]),tuple(k[1]),tuple(k[2])); p=tuple(p); r=make(kk,p)
        if not r or r[0]<4760: continue
        Q=r[1]; h=hash(tuple(Q)); 
        if h in seen: continue
        seen.add(h); C.append((kk,p,Q))
    if not C: continue
    G=prun([vrec(c[2]) for c in C],n=1); g+=1
    pop+= [(gv(q),c[0],c[1],q['score'],c[2]) for c,q in zip(C,G)]; pop.sort(key=lambda p:-p[0]); u={}
    for q in pop: u.setdefault((q[1],q[2][:3]),q)
    n={}; new=[]
    for q in sorted(u.values(),key=lambda p:-p[0]):
        z=(q[1][0],q[1][1][0]//4,q[1][2][1]//4); n[z]=n.get(z,0)+1
        if n[z]<=4: new.append(q)
    pop=new[:16]
    print(seed,g,len(C),round(time.time()-t0),[(round(q[0]),q[3]) for q in pop[:4]],flush=True); pickle.dump(pop,open('jq_%d.p'%seed,'wb'))
