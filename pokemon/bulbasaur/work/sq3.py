# sq2.py LOG T k secs n qt qw [Q0 env]
from crc import *; import multiprocessing as mp,os
C.seqopt3.restype=d_; C.seqopt3.argtypes=[ct.c_uint64,d_,dp,ct.c_int]+[d_]*6+[dp,dp]
C.mkspr(); C.setcfg(100,100,0x3ff,0x3ff,0,176); P_=lambda a:a.ctypes.data_as(dp)
def go(a):
    s0,k,q0,qr,qt,qw,secs,seed,wm=a; I=eval(os.environ.get('INIT','[]')); u=np.zeros(12); u[:len(I)]=I; b=np.zeros(24); s=C.seqopt3(seed,secs,P_(s0),k,q0,qr,qt,qw,wm,330.,P_(u),P_(b))
    if s<1000: return s,0,None,u,b
    t,v=cam([tuple(b[4+5*i:9+5*i]) for i in range(3)],b[0]-.02,b[0]+.02,0,.35,85.3,114.7,250,500); return s,t,v,u[:3*k],b
#TGS
def s0of(log,T,life=338.):
    Ls=[pickle.load(open(l,'rb')) for l in log.split(',')]; L=sorted([f for l in Ls for f in l],key=lambda f:f['T']); f=min(Ls[-1],key=lambda f:abs(f['T']-T)); out=[x for r in fr(f) for x in r]
    for r in fr(f):
        best=None
        for it in f['it']:
            if it['st']!=2: continue
            p=it['p']; d=math.hypot(p[0]-r[0],p[2]-r[1]); an=abs((math.atan2(p[0]-r[0],p[2]-r[1])-r[2]+math.pi)%(2*math.pi)-math.pi); t0=min(g['T'] for g in L if any(math.hypot(k['p'][0]-p[0],k['p'][2]-p[2])<2 and k['st']==2 for k in g['it'])); c=an*400+d*.2-(1e5 if f['T']-t0<=20 and math.sqrt(d*d+(p[1]-60)**2)<602 else 0)
            if best is None or c<best[0]: best=(c,p[0],p[2],max(1,338-(f['T']-t0)))
        out+=list(best[1:]) if best and r[3] in(1,2) else [r[0]+80,r[1],0.]
    return np.array(out,'f8'),f
if __name__=="__main__":
    T=int(sys.argv[2]); k,secs,n=int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); qt,qw=map(float,sys.argv[6:8]); sd=int(os.environ.get('SD',0))
    s0,f=s0of(sys.argv[1],T); q0=float(os.environ.get('Q0',f['q'][0])); print('from T',f['T'],'q %.3f'%q0)
    with mp.Pool(4) as p: r=p.map(go,[(s0,k,q0,.00008,qt,qw,secs,sd+i+1,60.) for i in range(n)],1)
    r.sort(key=lambda a:-a[1]); print([(round(a[0]),round(a[1])) for a in r],'evals',r[0][4][19])
    for a in r[:3]:
        if a[2] is not None: print('throws',a[3].round(1).tolist(),'t',a[4][2],a[4][3]); show(a[1],a[2])
    pickle.dump((s0,f['T'],r),open('sq2_%s.p'%os.environ.get('TG','x'),'wb'))
