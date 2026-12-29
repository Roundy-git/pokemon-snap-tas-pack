# offline aim search on BizHawk end states. args: seed secs outs...
import sys,pickle,glob,random,time,struct; sys.path.insert(0,'/tmp/w/emu')
from s1 import *
sd=int(sys.argv[1]); random.seed(sd); T0=time.time(); TL=float(sys.argv[2]); ST=[]
for a in sys.argv[3:]:
    for f in sorted(glob.glob(f'/tmp/w/{a}_*.p')):
        for i,r in enumerate(pickle.load(open(f,'rb'))):
            if r['ph'] and r['shots'] and (738<=r['shots'][0][4][2]<=752) and r['shots'][0][2]<-2112: ST.append((f[7:-2],i,r))
print(len(ST),'states'); H=[]
def cam(p): 
    s=getpk(p,0); return struct.unpack('>3f',p[8:20]),(s[1],s[2]+66,s[3])
def ev(L):
    ph=[]
    for j,a,b in L:
        p=ST[j][2]['ph'][0]; E,T=cam(p); at,_=aim_px(E,T,a,b); ph.append(setf(p,8,*E,*at))
    for q,s in zip(L,prun(ph)): H.append((s['score'],s['clr'][1]/max(1,s['tot'][1]),*q))
if len(sys.argv)>9: 0
import os
if os.path.exists('/tmp/bk/aims_1.p') and sd!=1:
    S0,H0=pickle.load(open('/tmp/bk/aims_1.p','rb')); K=[(x[0],x[1]) for x in ST]; H+=[(h[0],h[1],K.index(S0[h[2]][:2]),h[3],h[4]) for h in H0 if S0[h[2]][:2] in K]
ev([(random.randrange(len(ST)),random.uniform(33,39.5),random.uniform(16,18.8)) for _ in range(1500)])
while time.time()-T0<TL:
    top=sorted(set(H),reverse=True)[:40]; L=[]
    for _ in range(900): s=random.choice(top); g=random.choice((.02,.05,.12)); L.append((s[2],s[3]+random.gauss(0,g),s[4]+random.gauss(0,g)))
    ev(L+[(random.randrange(len(ST)),random.uniform(33,39.5),random.uniform(16,18.8)) for _ in range(300)])
    print(len(H),round(time.time()-T0),[(s,sum(h[0]==s for h in H)) for s in(4530,4520,4510,4500,4490,4480)],flush=True)
pickle.dump((ST,H),open(f'/tmp/bk/aims_{sd}.p','wb'))
for h in sorted(set(H),reverse=True)[:12]: print(h[0],round(h[1],3),ST[h[2]][:2],ST[h[2]][2]['shots'][0][1:5],round(h[3],3),round(h[4],3))
