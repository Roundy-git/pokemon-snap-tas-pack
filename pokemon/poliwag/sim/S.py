import fs; from fs import *
C=ct.CDLL('/srv/pw/s/sa.so'); FL2=C
for i,((a,t),(m,g)) in enumerate(sorted(M.items())):
    c=(np.array(g)&0x400!=0).astype('u1').copy(); m=(m.astype('f4')).copy(); keep+=[m,c]; C.setm(i,m.ctypes.data_as(fp),len(m)); C.setmc(i,c.ctypes.data_as(bp)); C.setid(a,round(t*2),i)
for n in ('setk','settol'): getattr(C,n).argtypes=[ct.c_double]
C.sete.argtypes=C.setoff.argtypes=[ct.c_double]*2; C.setk(.4); C.sete(0,0); C.setlim.argtypes=[ct.c_double]*3
O=np.array([3000.,0,-5000.])
T=(terr[0]+O.astype('f4')).astype('f4'); kp=T[:,:,1].max(1)>25; T=T[kp].copy(); TCw=TC[kp].copy(); C.sett(T.ctypes.data_as(fp),len(T),TCw.ctypes.data_as(bp))
_,_ram=pickle.load(open('/srv/pw/t/tr.p','rb')); RB=ct.create_string_buffer(_ram[2594],0x800000); C.init(RB)
R0,R1=[pickle.load(open('/srv/pw/t/rail%d.p'%k,'rb')) for k in(0,10)]
q=np.linspace(0,2,1001)
def tb(R):
    a=np.array([(b-1+p,E[0],E[2]) for b,p,E,_,_ in R if b>=1]); _,i=np.unique(a[:,0],return_index=True); a=a[i]; return np.interp(q,a[:,0],a[:,1]),np.interp(q,a[:,0],a[:,2])
r0,r1=tb(R0),tb(R1); RT=np.stack([q,*r0,*r1],1).copy(); C.setrail(RT.ctypes.data_as(dp),1001)
PTS=np.array([[(1716.4,-3313.0),(2176,-3602),(2547,-3731),(3007.8,-3849.7)],[(1991.9,-3298.4),(2284,-3420),(2590,-3524),(3047.4,-3743.7)],[(1908.1,-3620.2),(2128,-3866),(2464,-3873),(2848.9,-3982.1)]]).copy(); C.setpts(PTS.ctypes.data_as(dp))
C.setlim(.00173,.785,1.35); C.anneal.restype=C.score.restype=ct.c_double; C.anneal.argtypes=[ct.c_uint64,ct.c_double,dp,ct.c_void_p]; C.score.argtypes=[dp,ct.POINTER(ct.c_int),ct.c_int]
import os
TIE=int(os.environ.get('TIE','-1')); OB=float(os.environ.get('OB','6')); OC=float(os.environ.get('OC','-1.4')); C.settie.argtypes=[ct.c_int,ct.c_double,ct.c_double]; C.settie(TIE,OB,OC)
C.setord(int(os.environ.get('ORD','0')))
C.fixyaw.argtypes=[ct.c_int,ct.c_void_p]
if TIE==8: C.setlim(.00185,.785,1.35)
if TIE==0: C.setlim(.00173,.785,.19)
def fix(v):
    v=np.array(v); 
    if TIE==8: v[10]=2; v[13]=v[16]=3; v[2]=100+15*math.cos(2*math.pi*(1394+v[11]/.35-1502)/240); v[14]=v[11]-1.4; v[17]=v[11]-8.75
    elif TIE==9: v[10]=2; v[13]=v[16]=3; v[17]=v[14]+OC
    elif TIE>=0: v[[10,13,16]]=TIE; v[14]=v[11]+OB; v[17]=v[11]+OC
    return v
def run(seed,secs,init=None):
    b=np.zeros(19); s=C.anneal(seed,secs,b.ctypes.data_as(dp),None if init is None else init.ctypes.data); return s,fix(b)
def sc(v):
    o=(ct.c_int*20)(); v=np.array(v,'f8'); s=C.score(v.ctypes.data_as(dp),o,0); return s,np.array(o).reshape(4,5)
if __name__=='__main__':
    import multiprocessing as mp
    print('terrain',len(T))
    n=int(sys.argv[1]); secs=float(sys.argv[2])
    t0=int(sys.argv[3]) if len(sys.argv)>3 else 1
    with mp.Pool(4) as p: r=p.starmap(run,[(t0+i,secs) for i in range(n)])
    r.sort(key=lambda a:-a[0]); pickle.dump(r,open('/srv/pw/s/res%d.p'%t0,'wb'))
    for s,v in r[:8]: print(round(s),[round(float(x),3) for x in v],sc(v)[1][:,3].tolist(),sc(v)[1][:,2].tolist())
    print([round(a) for a,_ in r])
