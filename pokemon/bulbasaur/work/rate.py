import sys,pickle; sys.path[:0]=['/srv/bb/s']
from B import *
C.camopt.restype=d_; C.camopt.argtypes=[ct.c_uint64,dp]+[d_]*6+[ct.c_int]*2+[dp]
eyy=lambda T:max(85.3,min(114.7,100-14.7*math.cos(2*math.pi*(T-2341)/240)))
def cam(mons,qa,qb,la,lb,ya,yb,n0=250,n1=700,seed=1):
    """mons [(x,z,yaw,a,t)], main first tried for each EAT"""
    best=(0,None)
    for j in range(3):
        if mons[j][3]!=9: continue
        v=np.zeros(22); o=[mons[j]]+[mons[k] for k in range(3) if k!=j]; v[5:20]=[x for m in o for x in m]
        b=np.zeros(22); s=C.camopt(seed,v.ctypes.data_as(dp),qa,qb,la,lb,ya,yb,n0,n1,b.ctypes.data_as(dp))
        if s>best[0]: best=(s,b)
    return best
def mm(f,AI): return [(m['x'],m['z'],m['yaw'],AI[m['anim']],min(m['at'],[119,319,49,79,79,79,69,19,141,175][AI[m['anim']]])) for m in f['m']]
AI={0x80121410:0,0x80123320:1,0x80124c20:2,0x8011f9d0:3,0x80120850:4,0x80125f00:5,0x80126680:6,0x80121a50:7,0x80125130:8,0x801283c0:9}
if __name__=='__main__':
    import multiprocessing as mp
    def go(a):
        f,free=a; T=f['T']; q=f['q'][0]
        try: ms=mm(f,AI)
        except KeyError: return T,0,None
        if len(ms)<3 or max(0,*[0 if m[3]==9 else 1 for m in ms])>0 and not free: return T,0,None
        y=eyy(T); s,b=cam(ms,q-.0,q+.12,0,.4,y-1,y+1) if not free else cam(ms,q-.25,q+.35,0,1,85.3,114.7,500,1500)
        return T,s,b
    L=pickle.load(open(sys.argv[1],'rb'))[::int(sys.argv[2])]; free=len(sys.argv)>3
    with mp.Pool(4) as p: r=p.map(go,[(f,free) for f in L],1)
    for T,s,b in r: print(T,round(s),end=' | ')
    r=[k for k in r if k[1]]; r.sort(key=lambda k:-k[1]); print()
    for T,s,b in r[:4]: print(T); show(s,b)
