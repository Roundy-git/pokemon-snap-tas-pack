# sq.py LOG T k secs n qr qt qw : search throw sequences from a logged frame
from crc import *; import multiprocessing as mp
C.seqopt.restype=d_; C.seqopt.argtypes=[ct.c_uint64,d_,dp,ct.c_int]+[d_]*6+[dp,dp]
C.refine.restype=d_; C.refine.argtypes=[ct.c_uint64,d_,dp,ct.c_int]+[d_]*6+[dp,dp,dp]
C.setcfg(100,100,0x3ff,0x3ff,0,176)
P_=lambda a:a.ctypes.data_as(dp)
def go(a):
    s0,k,q0,qr,qt,qw,secs,seed,wm=a; u=np.zeros(12); b=np.zeros(24); s=C.seqopt(seed,secs,P_(s0),k,q0,qr,qt,qw,wm,330.,P_(u),P_(b))
    if s<1000: return s,0,None,u,b
    v=np.zeros(22); C.refine(seed,secs*4,P_(s0),k,q0,qr,qt,qw,wm,330.,P_(u),P_(b),P_(v)); t=sc(v)[0]; return s,t,v,u[:3*k],b
if __name__=="__main__":
    L=pickle.load(open(sys.argv[1],'rb')); T=int(sys.argv[2]); k,secs,n=int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); qr,qt,qw=map(float,sys.argv[6:9]); wm=float(sys.argv[9]) if len(sys.argv)>9 else 60.
    f=min(L,key=lambda f:abs(f['T']-T)); ap=[i for i in f['it'] if i['st']==2]; ap=ap[-1]['p'] if ap else [f['m'][1]['x'],0,f['m'][1]['z']]
    s0=np.array([x for r in fr(f) for x in r]+[ap[0],ap[2],float(sys.argv[10]) if len(sys.argv)>10 else 338.],'f8'); print('from T',f['T'],'q %.3f'%f['q'][0],s0.round(1).tolist())
    import os; Q0=float(os.environ.get('Q0',f['q'][0]))
    with mp.Pool(4) as p: r=p.map(go,[(s0,k,Q0,qr,qt,qw,secs,i+1,wm) for i in range(n)],1)
    r.sort(key=lambda a:-a[1]); print([(round(a[0]),round(a[1])) for a in r])
    for a in r[:3]:
        if a[2] is not None: print('throws',a[3].round().tolist(),'t',a[4][2],a[4][3]); show(a[1],a[2])
    pickle.dump((s0,f['T'],r),open('sq.p','wb'))
