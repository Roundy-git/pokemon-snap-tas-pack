from s1 import *; from hm import ground,BAD; import random,collections
seed=int(sys.argv[1]); random.seed(seed); N=int(sys.argv[2]); t0=time.time(); ph=[];meta=[]
while len(ph)<N:
    x=random.uniform(-2119,-2104); t=random.uniform(0,6); px=random.uniform(5,20); py=random.uniform(3.5,9.5); mx=random.uniform(31,42); D=random.uniform(222,262)
    E=eye_at(x); at,_=aim_px(E,M2C,px,py)
    yaw=math.atan2(at[0]-E[0],at[2]-E[2])-math.atan((mx-32)/fl); 
    X,Z=E[0]+D*math.sin(yaw),E[2]+D*math.cos(yaw); g=ground(X,Z)
    if g is None or g[1] in BAD: continue
    p=setf(base,8,*E,*at); p=setpk(p,1,t=t); p=setpk(p,0,X,g[0],Z,math.atan2(E[0]-X,E[2]-Z)+.2); ph.append(p); meta.append((x,t,px,py,mx,D,X,g[0],Z))
r=prun(ph); pickle.dump((meta,r,ph),open(f'/tmp/w/s3_{seed}.p','wb'))
print(len(ph),time.time()-t0); print(sorted(collections.Counter(a['score'] for a in r if a['score']>=4400).items()))
for a,m in sorted(zip(r,meta),key=lambda q:-q[0]['score'])[:8]: print(a['score'],a['same'],'M1',a['px'][0],a['clr'][0],a['tot'][0],'M2',a['clr'][1],a['tot'][1],'M3',a['clr'][6],a['tot'][6],[round(v,2) for v in m])
