from rs2 import *; import time
from multiprocessing import Pool
L.setshp.argtypes=[ct.c_double]; L.settp.argtypes=[ct.c_double]; T0=time.time(); A5=A0[5]; TL=float(sys.argv[2]); SB=int(sys.argv[3]); IN=sys.argv[4].split(',')
SE=[r for fn in IN for r in pickle.load(open(fn,'rb'))]
def sync(q):
    d=int((round(q[13])-round(q[5]))/2); t=int(q[16])-A5
    if t+d>63: t=63-d
    if t+d<0: t=-d
    q[16]=A5+t; q[8]=A5+t+d; return q
def su(): L.setsyn(3); L.setshp(0.); L.setmind(60.); L.setanm(1<<5,63,0); pr([200,55,200],[300,63,330])
C=[r for r in SE if 1.08<=PR[int(r[4][0])]<=1.33 and 195<=r[4][5]<=302 and 195<=r[4][13]<=332 and r[4][9]>47]
C.sort(key=lambda r:-r[0]); U={}
for r in C: U.setdefault((r[2],int(r[4][5])//3,int(r[4][13])//3,int(r[4][12])//6),r)
C=list(U.values())[:60]
def f(s):
    if time.time()-T0>TL: return None
    su(); lo,hi=[int(np.searchsorted(PR,x)) for x in (1.08,1.33)]; rng=np.random.RandomState(SB+s)
    r=C[min(int(rng.exponential(18)),len(C)-1)]; a=r[2]; q=np.array(r[4]); q[9]=min(max(q[9],55),63); 
    if rng.rand()<.5: q[12]=A5+rng.randint(64)
    q=sync(q); L.settp(60.); _,_,q=anneal(a,7,lo,hi,1200,SB+s*7,q); L.settp(15.); _,_,q=anneal(a,7,lo,hi,1000,SB+s*7+1,q); L.settp(4.); v,x,q=anneal(a,7,lo,hi,800,SB+s*7+2,q)
    return v,x,a,'f',q
if __name__=='__main__':
    R=[r for r in Pool(4).imap_unordered(f,range(100000)) if r] if 0 else []
    with Pool(4) as P:
        for r in P.imap_unordered(f,range(4000)):
            if r: R.append(r)
    R=[r for r in R if abs((int(r[4][8])-int(r[4][16]))-(r[4][13]-r[4][5])/2)<=1.6]; R.sort(key=lambda r:-r[0]); pickle.dump(R,open(sys.argv[1],'wb')); print(len(R),len(C),'%.0f s'%(time.time()-T0),[round(r[0]) for r in R[:15]])
    for r in R[:10]: print(round(r[0]),'main',r[2],'p%.3f la%.2f'%(PR[int(r[4][0])],r[4][1]),[(int(round(r[4][5+4*j])),int(r[4][8+4*j])-A5) for j in range(3)])
