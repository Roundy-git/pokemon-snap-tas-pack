import random,collections
from s1 import *; from hm import ground,BAD
random.seed(int(sys.argv[1])); N=int(sys.argv[2]); t0=time.time(); reach=pickle.load(open('/tmp/w/reach.p','rb'))
P5=[s['eye'] for s in L if 178<=s['f']<=420]; ph=[];meta=[]; tries=collections.Counter(); hit=collections.Counter()
while len(ph)<N:
    i=random.randrange(len(P5)-1); k=random.random(); E=[P5[i][j]+k*(P5[i+1][j]-P5[i][j]) for j in range(3)]; b=round(E[0]/20)*20; tries[b]+=1
    X,Z=random.choice(reach); X+=random.uniform(-10,10); Z+=random.uniform(-10,10); g=ground(X,Z)
    D=math.dist((X,g[0]+92 if 0 else E[1],Z),E)
    if not 215<=D<=262: continue
    yb=math.atan2(X-E[0],Z-E[2]); y2=math.atan2(-450-E[0],160-E[2]); sep=math.degrees((y2-yb+math.pi)%(2*math.pi)-math.pi)
    if not 8<abs(sep)<30: continue
    # center front Meowth at px mx,my then require M2 in frame
    mx,my=random.uniform(24,42),random.uniform(22,27); at,_=aim_px(E,(X,g[0]+47,Z),mx,my)
    fy=math.atan2(at[0]-E[0],at[2]-E[2]); off=32-fl*math.tan(y2-fy) if abs(y2-fy)<1 else 99
    if not 3<off<61: continue
    hit[b]+=1; p=setf(base,8,*E,*at); p=setpk(p,1,t=random.uniform(0,50)); p=setpk(p,0,X,g[0],Z,math.atan2(E[0]-X,E[2]-Z)+.2); ph.append(p); meta.append((b,E[0],X,Z,D,sep,mx,my))
r=prun(ph); pickle.dump((meta,r,ph),open(f'/tmp/w/s5_{sys.argv[1]}.p','wb')); print(len(ph),time.time()-t0)
G=collections.defaultdict(list)
for m,a in zip(meta,r): G[m[0]].append((a['score'],a['same'],a['clr'][0]>=760,a['tot'][1],m[5],a['clr'][1]))
print('cartx n  mean_score  P(size/pose max) mean_bonus|max P(bonus>=70|max) best  M2 side')
for b,v in sorted(G.items()):
    ok=[q for q in v if q[0]>=4390]; print(b,len(v),round(sum(q[0] for q in v)/len(v)),round(len(ok)/len(v),2),ok and round(sum(q[1] for q in ok)/len(ok)),ok and round(sum(q[1]>=70 for q in ok)/len(ok),2),max(q[0] for q in v),'sep %.0f..%.0f'%(min(q[4] for q in v),max(q[4] for q in v)),'M2 clr max',max(q[5] for q in v))
