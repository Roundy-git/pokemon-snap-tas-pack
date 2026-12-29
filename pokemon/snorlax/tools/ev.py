from sl import *
import random,glob; random.seed(int(sys.argv[1])); G=int(sys.argv[2]); n=int(sys.argv[3]); t0=time.time()
Y=struct.unpack('>f',bytes.fromhex('402d9168'))[0]
fit=lambda a:(lambda c,t: 0 if a['px'][2]==0 or a['ctr'][2]==0 else min(1,.2+.8*(min(c,768)-4)/764)*min(1,c/t))(a['clr'][2],a['tot'][2]) if a['tot'][2] else 0
pool={}
for f in glob.glob('/tmp/w/sc4_*.p')+glob.glob('/tmp/w/ev_*.p'):
    M,r=pickle.load(open(f,'rb'))[:2]
    for m,a in zip(M,r): pool[tuple(m)]=(fit(a),S(a))
pool[(352.7584,25.0,20.5,40.0)]=(.8272,(4060,790,955,955))
allM=[];allr=[]
for g in range(G):
    top=sorted(pool,key=lambda m:-pool[m][0]); par=[]
    seen=[]
    for m in top:
        if all(abs(m[0]-q[0])>.6 or m[1]!=q[1] or abs(m[2]-q[2])>.3 for q in seen): seen.append(m)
        if len(seen)>=50: break
    M=[]
    for _ in range(n):
        p=random.choice(seen); s=random.choice([.05,.2,.6]); M.append((min(399,max(240,p[0]+random.gauss(0,s*6))),max(22,round((p[1]+random.choice([0,0,0,-.2,.2]))*5)/5),p[2]+random.gauss(0,s),p[3]+random.gauss(0,s)))
    r=prun([mk(at_x(m[0]),None,*m[1:]) for m in M])
    for m,a in zip(M,r): pool[m]=(fit(a),S(a)); allM.append(m); allr.append(a)
    b=sorted(pool,key=lambda m:-pool[m][0])[:4]; print(g,round(time.time()-t0),[(tuple(round(v,2) for v in m),round(pool[m][0],4),pool[m][1]) for m in b],flush=True)
pickle.dump((allM,allr),open(f'/tmp/w/ev_{sys.argv[1]}.p','wb'))
import collections; print(sorted(collections.Counter(a['score'] for a in allr).items(),reverse=True)[:5])
