from pl import *; from path import PA; import time
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); TM={2:63,6:36,5:120,8:35,4:16}
pa={k:np.array(sorted(PA[k])) for k in PA}
def loc(k,u): a=pa[k]; j=min(len(a)-1,max(0,np.searchsorted(a[:,0],u)-1)); j2=min(len(a)-1,j+1); f=0 if j2==j else np.clip((u-a[j,0])/(a[j2,0]-a[j,0]),0,1); return a[j,1:4]*(1-f)+a[j2,1:4]*f, a[j if f<.5 else j2,4]
def mk(x):
    m,who,am,tm,on,u,a2,t2,ox,oy=x; who=int(who); S=[(A,YA),(B,YB)]; s,y=S[who]; o=1-who
    if on: p2=(int(a2),t2,*S[o],5)
    else: q,yy=loc(o,u); p2=(int(a2),t2,q,yy,0)
    yw,pt=aimat(m,s+[0,55,0]); return rec(m,yw+ox,pt+oy,[(int(am),tm,s,y,5),p2])
P0=pickle.load(open("evo2_1.p","rb"))
def rnd(): a2=rng.choice([4,5]); return [rng.uniform(3.80,3.90),0,rng.choice([2,2,6]),rng.uniform(0,36),0,rng.uniform(.8,1),a2,rng.uniform(0,TM[a2]),rng.uniform(-.05,.17),rng.uniform(-.1,.12)]
def old():
    who=rng.integers(2); on=rng.random()<.4; am=rng.choice([2,2,6]); a2=rng.choice([2,5,6,8]) if on else rng.choice([4,5]); return [rng.uniform(3.68,3.98),who,am,rng.uniform(0,TM[am]),on,rng.uniform(.7,1),a2,rng.uniform(0,TM[a2]),rng.uniform(-.17,.17),rng.uniform(-.1,.1)]
def mut(x,s):
    x=list(x); x[0]+=rng.normal(0,.02*s); x[3]=(x[3]+rng.normal(0,6*s))%TM[int(x[2])]; x[5]=min(1,x[5]+rng.normal(0,.03*s)); x[7]=(x[7]+rng.normal(0,8*s))%TM[int(x[6])]; x[8]+=rng.normal(0,.03*s); x[9]+=rng.normal(0,.03*s)
    return x
X=[rnd() for _ in range(3000)]; pool=[]; s=1.
while True:
    R=prun([mk(x) for x in X],n=4); pool+=[(r['score'],r['clr'][0]+r['clr'][1]*.5,x,r) for x,r in zip(X,R)]; pool.sort(key=lambda z:(-z[0],-z[1]))
    # keep niches: (main, on stump, anims)
    N={}
    for z in pool: N.setdefault((z[2][2],z[2][6]),[]).append(z)
    pool=[z for v in N.values() for z in v[:60]]
    if time.time()-t0>92: break
    X=[mut(v[rng.integers(min(len(v),60))][2],s) for v in N.values() for _ in range(400)]; s=max(.12,s*.82)
for k,v in N.items(): z=v[0]; print('main',k,z[0],'clr',z[3]['clr'][:2],'tot',z[3]['tot'][:2],z[3]['same'],[round(float(q),3) for q in z[2]])
pickle.dump(pool,open('evo3_%s.p'%sys.argv[1],'wb'))
