# sq2.py LOG T k secs n qt qw [Q0 env]
from crc import *; import multiprocessing as mp,os
C.seqopt2.restype=d_; C.seqopt2.argtypes=[ct.c_uint64,d_,dp,ct.c_int]+[d_]*6+[dp,dp]
C.setcfg(100,100,0x3ff,0x3ff,0,176); P_=lambda a:a.ctypes.data_as(dp)
def go(a):
    s0,k,q0,qr,qt,qw,secs,seed,wm=a; I=eval(os.environ.get('INIT','[]')); u=np.zeros(12); u[:len(I)]=I; b=np.zeros(24); s=C.seqopt2(seed,secs,P_(s0),k,q0,qr,qt,qw,wm,330.,P_(u),P_(b))
    if s<1000: return s,0,None,u,b
    t,v=cam([tuple(b[4+5*i:9+5*i]) for i in range(3)],b[0]-.02,b[0]+.02,0,.35,85.3,114.7,250,500); return s,t,v,u[:3*k],b
#TGS
def s0of(log,T,life=338.):
    L=pickle.load(open(log,'rb')); f=min(L,key=lambda f:abs(f['T']-T)); ap=[i for i in f['it'] if i['st']==2]; ap=ap[-1]['p'] if ap else [f['m'][1]['x'],0,f['m'][1]['z']]
    return np.array([x for r in fr(f) for x in r]+[ap[0],ap[2],life],'f8'),f
if __name__=="__main__":
    T=int(sys.argv[2]); k,secs,n=int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); qt,qw=map(float,sys.argv[6:8]); sd=int(os.environ.get('SD',0))
    s0,f=s0of(sys.argv[1],T); q0=float(os.environ.get('Q0',f['q'][0])); print('from T',f['T'],'q %.3f'%q0)
    with mp.Pool(4) as p: r=p.map(go,[(s0,k,q0,.00008,qt,qw,secs,sd+i+1,60.) for i in range(n)],1)
    r.sort(key=lambda a:-a[1]); print([(round(a[0]),round(a[1])) for a in r],'evals',r[0][4][19])
    for a in r[:3]:
        if a[2] is not None: print('throws',a[3].round(1).tolist(),'t',a[4][2],a[4][3]); show(a[1],a[2])
    pickle.dump((s0,f['T'],r),open('sq2_%s.p'%os.environ.get('TG','x'),'wb'))
