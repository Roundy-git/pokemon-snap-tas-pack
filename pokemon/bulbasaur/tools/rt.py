from G import *
import rate
# rt.py TAG STATE SECS SEED x0 x1 z0 z1 waitmax
tag,st,secs,seed=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); X=[float(a) for a in sys.argv[5:10]]
rng=np.random.default_rng(seed); g=P(tag); e=g.e; t0=time.time(); i=0; OUT=[]
best=0
while time.time()-t0<secs:
    g.load(st); x,z,w=rng.uniform(X[0],X[1]),rng.uniform(X[2],X[3]),int(rng.uniform(0,X[4])); L=[]
    ride(g,w); T1=trk(g,T_land(g,x,z),verb=0,tol=.006)
    if T1 is None: continue
    ride(g,24); nm='%s_%d'%(tag,i); n=0; seen=0; top=(0,None,None)
    while n<330:
        g.step(); n+=1
        ms=g.mons()
        if len(ms)<3: break
        ea=sum(AN.get(m['anim'])=='EAT' for m in ms)
        if ea==3: seen+=1
        if n%6==0 and ea>=2:
            L.append(full(g))
        if n>200 and ea<2 and seen: break
        if n>260 and ea==0: break
    for f in L[::2]:
        s,b=rate.cam(rate.mm(f,rate.AI),f['q'][0]-.03,f['q'][0]+.12,0,.5,85.3,114.7,120,300)
        if s>top[0]: top=(s,b,f['T'])
    ap=[(round(it['p'][0]),round(it['p'][2])) for it in L[0]['it'] if it['st']==2] if L else []
    print(tag,i,'w%d (%.0f,%.0f)'%(w,x,z),ap,'3eat',seen,'score %.0f T%s'%(top[0],top[2]),flush=True)
    if top[1] is not None and top[0]>best: rate.show(top[0],top[1]); best=top[0]
    OUT.append(dict(w=w,x=x,z=z,T1=T1,top=top,L=L,inp=list(g.inp),st=st)); i+=1
pickle.dump(OUT,open('rt_%s.p'%tag,'wb')); e.close()
