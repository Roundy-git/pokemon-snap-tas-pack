from G import *
import rate
# rt2.py TAG STATE SECS SEED x0 x1 z0 z1 waitmax steps_after : random throw, stall the cart, rate at jump frames; saves state of best
tag,st,secs,seed=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); X=[float(a) for a in sys.argv[5:11]]
rng=np.random.default_rng(seed); g=P(tag); t0=time.time(); i=0; OUT=[]; best=0
while time.time()-t0<secs:
    g.on=None; g.load(st); x,z,w=rng.uniform(X[0],X[1]),rng.uniform(X[2],X[3]),int(rng.uniform(0,X[4])); L=[]
    ride(g,w); T1=trk(g,T_land(g,x,z),verb=0,tol=.006)
    if T1 is None: continue
    q1=g.q()[0]
    def on(s):
        if s.T-T1>30 and (s.T//2)%3==0: L.append(full(s))
    ride(g,4); g.on=on; stall(g,lambda:g.T>T1+X[5]); g.on=None
    n3=sum(sum(AN.get(m['anim'])=='EAT' for m in f['m'])==3 for f in L)*6
    top=[(0,None,0),(0,None,0)]
    for f in L:
        if len(f['m'])<3: continue
        try: M=rate.mm(f,rate.AI)
        except KeyError: continue
        if sum(m[3]==9 for m in M)<3 or not any(97<=m[4]<=110 for m in M): continue
        q=f['q'][0]
        s,b=rate.cam(M,q-.005,q+.05,0,.35,85.3,114.7,100,250)
        if s>top[0][0]: top[0]=(s,b,f['T'])
        s,b=rate.cam(M,1.2,1.6,0,.8,85.3,114.7,250,300)
        if s>top[1][0]: top[1]=(s,b,f['T'])
    ap=[(round(a['p'][0]),round(a['p'][2])) for a in L[0]['it'] if a['st']==2]
    print(tag,i,'w%d (%.0f,%.0f)'%(w,x,z),ap,'q1 %.3f 3eat %d score %.0f T%d / free %.0f T%d'%(q1,n3,top[0][0],top[0][2],top[1][0],top[1][2]),[(round(m['x']),round(m['z']),round(m['yaw'],1),AN.get(m['anim']),round(m['at'])) for m in L[-1]['m']] if n3==0 else '',flush=True)
    sc=top[0][0]+.3*top[1][0]
    if sc>best:
        best=sc; [rate.show(t[0],t[1]) for t in top if t[1] is not None]; g.save(tag)
    OUT.append(dict(w=w,x=x,z=z,T1=T1,top=top,L=L[::2],inp=list(g.inp),st=st)); i+=1
pickle.dump(OUT,open('rt_%s.p'%tag,'wb')); g.e.close()
