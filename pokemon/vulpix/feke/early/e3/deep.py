# deep.py pats seed secs tag T : keep improving the best rides (exact simulator, camera turn counted), sharing through the pool
from tune import *
pats,seed,secs,TG,T=sys.argv[1].split(','),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4],float(sys.argv[5]); t0=time.time(); r0=random.Random(seed); k=seed*10000; best=0
while time.time()-t0<secs-22:
    F=sorted(glob.glob('/srv/v/pool/%s_*.p'%TG)+sum([glob.glob('/srv/v/pool/'+p) for p in pats],[]),key=lambda f:-int(f.split('_')[-3])); seen=set(); Q=[]
    for f in F[:200]:
        o=pickle.load(open(f,'rb')); s=(o[3],)+tuple((x[2]//4,x[3]//4,(x[1]+x[6])//4) for x in o[1])
        if s not in seen: seen.add(s); Q.append(o)
    o=Q[min(len(Q)-1,int(r0.expovariate(1/3.)))]; w=ldw(o[3]); w.nrand=0; k+=1; r=tune(bytes(w),o[1],o[2],20,k,T*r0.choice([.3,1,2]))
    if r[3]: pickle.dump((r[3],r[1],r[2],o[3]),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,r[3],seed,k),'wb'))
    if r[3]>best: best=r[3]; print('%4d'%(time.time()-t0),seed,round(o[0]),'->',round(r[3],1),o[3],r[1],'bt',r[2],flush=True)
