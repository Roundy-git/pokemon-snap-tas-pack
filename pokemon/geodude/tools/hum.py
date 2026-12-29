from ge import *; import time
L.polish.restype=ct.c_double; L.polish.argtypes=[ct.c_int,dp,ip,ct.c_int,ct.c_double,ct.c_double,dp,dp,ip,ip]
ia_={SA[i][6]:i for i in range(NA)}; ib_={SB[i][6]:i for i in range(NB)}
lo,hi=da([.930,0,-10.3]),da([.945,.3,10.3]); q0=[.9374,.13,9.1,2.92,-.0145]
t=time.time(); [score(1,q0,[36,146]) for _ in range(300)]; print('ms',(time.time()-t)/.3)
def best(q,nA,nB,free=1,n=1200):
    st=ia([ia_[nA],ib_[nB]]); r=None
    for _ in range(3):
        a=list(q); l,h=(lo,hi) if free else (da([a[0]-1e-6,a[1]-1e-6,a[2]-1e-6]),da([a[0]+1e-6,a[1]+1e-6,a[2]+1e-6])); z=da(a); v=L.polish(1,z,st,n,3.,1.,l,h,ia([ia_[nA]]*2),ia([ib_[nB]]*2)); r=max(r or (0,[0]*5),(v,list(z)[:5]))
    return r
def odds(q,nA,nB,s,n=300,rng=np.random.default_rng(0)):
    v=np.array([score(1,[q[0],q[1],q[2],q[3]+a*s,q[4]+b*s],[ia_[nA],ib_[nB]])[0] for a,b in rng.normal(0,1,(n,2))]); return [round(float((v>=t).mean())*100) for t in (4400,4430,4450,4460)]
if __name__=='__main__':
    print('photo time offset (steps, both), best aim+spot; odds 4400/4430/4450/4460+ at 0.1 and 0.25 deg')
    for d in (-4,-3,-2,-1,0,1,2,3,4,6):
        b=best(q0,37+d,147+d); print(d,round(b[0]),odds(b[1],37+d,147+d,.00175),odds(b[1],37+d,147+d,.0044),flush=True)
    print('gap error (A hit late +)')
    for d in (-12,-8,-5,-3,0,3,5,8,12):
        b=max((best(q0,38+p-d,147+p) +(p,) for p in (-4,-2,0,2) if 38+p-d in ia_),key=lambda z:z[0]); p=b[2]; print(d,p,round(b[0]),odds(b[1],38+p-d,147+p,.0044),flush=True)
