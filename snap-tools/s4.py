from s1 import *; from hm import ground,BAD; import random,collections
random.seed(int(sys.argv[1])); files=sys.argv[2].split(','); t0=time.time(); pool=[]
for f in files:
    m,r,_=pickle.load(open(f'/tmp/w/{f}.p','rb')); pool+=[(a['score'],a['clr'][1]/max(1,a['tot'][1]),q[:6]) for a,q in zip(r,m)]
pool=[p[2] for p in sorted(pool,reverse=True)[:int(sys.argv[4]) if len(sys.argv)>4 else 12]]; ph=[];meta=[]
sc=float(sys.argv[3])
while len(ph)<2300:
    b=random.choice(pool); x,t,px,py,mx,D=[v+random.gauss(0,s*sc) for v,s in zip(b,(.8,.6,.5,.5,.4,1.5))]
    t%=50; E=eye_at(x)
    at,_=aim_px(E,M2C,px,py); yaw=math.atan2(at[0]-E[0],at[2]-E[2])-math.atan((mx-32)/fl); X,Z=E[0]+D*math.sin(yaw),E[2]+D*math.cos(yaw); g=ground(X,Z)
    if g is None or g[1] in BAD: continue
    p=setf(base,8,*E,*at); p=setpk(p,1,t=t); p=setpk(p,0,X,g[0],Z,math.atan2(E[0]-X,E[2]-Z)+.2); ph.append(p); meta.append((x,t,px,py,mx,D,X,g[0],Z))
r=prun(ph); pickle.dump((meta,r,ph),open(f'/tmp/w/s4_{sys.argv[1]}.p','wb'))
print(len(ph),time.time()-t0); print(sorted(collections.Counter(a['score'] for a in r if a['score']>=4460).items()))
for a,m in sorted(zip(r,meta),key=lambda q:-q[0]['score'])[:7]: print(a['score'],a['same'],'M1',a['px'][0],a['clr'][0],a['tot'][0],'M2',a['clr'][1],a['tot'][1],'M3',a['clr'][6],a['tot'][6],[round(v,2) for v in m])
