# evolutionary search over cart x, Meowth-2 idle phase, aim; front Meowth removed
from s1 import *
import random; sd=int(sys.argv[1]); random.seed(sd); t0=time.time()
def mk(g): x,t,px,py=g; E=eye_at(x); at,_=aim_px(E,(-1887,329,733),max(24,min(39,px)),max(13,min(22,py))); return setpk(setf(hid,8,*E,*at),1,t=t%50)
def rnd(): return (random.uniform(-2124,-2100),random.uniform(0,50) if random.random()<.4 else random.uniform(0,8),random.uniform(25,38),random.uniform(14,21))
def fit(a): c,n=a['clr'][1],a['tot'][1]; return ((min(1,c/n)*((c-4)*.8/764+.2)*1000) if n and c>=4 else 0,c,n)
f='/tmp/w/optc_%d.p'%sd; A=pickle.load(open(f,'rb')) if os.path.exists(f) else []
while time.time()-t0<float(sys.argv[2]):
    top=sorted(A,reverse=True)[:random.choice([15,60,200])]; G=[]
    for i in range(300):
        if not top or random.random()<.35: G.append(rnd())
        else:
            g=random.choice(top)[1]; s=random.choice([.1,.3,1]); G.append((g[0]+random.gauss(0,3*s),(g[1]+random.gauss(0,1.5*s))%50,g[2]+random.gauss(0,.5*s)+random.choice([0,0,1,-1]),g[3]+random.gauss(0,.5*s)))
    r=prun([mk(g) for g in G],n=int(sys.argv[3])); A+=[(fit(a),g) for a,g in zip(r,G)]
pickle.dump(A,open(f,'wb')); print(len(A),'bonus>=100',sum(a[0][0]>=95 for a in A),'>=110',sum(a[0][0]>=105 for a in A),'>=120',sum(a[0][0]>=115 for a in A))
for a in sorted(A,reverse=True)[:6]: print([round(v,1) for v in a[0]],[round(v,2) for v in a[1]])
