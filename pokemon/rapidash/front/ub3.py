from rs2 import *; import time
from multiprocessing import Pool
# constrained: p2 idx>=I2; windows; use mask; seeds from ub2 results
L.setshp.argtypes=[ct.c_double]; L.settp.argtypes=[ct.c_double]; T0=time.time()
out,TL,I2,WINS=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),eval(sys.argv[4])
SE=[r for r in pickle.load(open('u2c.p','rb'))+pickle.load(open('u2a.p','rb'))+pickle.load(open('u2b.p','rb'))]
def f(j):
    w,s=j
    if time.time()-T0>TL: return None
    L.setsyn(0); L.setshp(0.); L.setmind(60.); L.setanm(1<<5,63,0); pr([0,I2,0],[len(p)-1 for p in PATH]); lo,hi=[min(int(np.searchsorted(PR,x)),len(PR)-2) for x in w]
    C=[r for r in SE if lo<=r[4][0]<=hi and r[4][9]>I2-8]; C.sort(key=lambda r:-r[0]); C=C[:24]; b=None
    if s%4==3 or not C:
        a=s%3; L.settp(40.); v,x,q=anneal(a,7,lo,hi,2500,s*17+3)
    else: r=C[(s*7)%len(C)]; a=r[2]; q=np.array(r[4]); q[9]=max(q[9],I2)
    for n in range(8): 
        L.settp([40.,15.,25.,6.][n%4]); v,x,q=anneal(a,7,lo,hi,1500,s*97+n,q)
        if b is None or v>b[0]: b=(v,x,a,w,q.copy())
    return b
if __name__=='__main__':
    R=[r for r in Pool(4).imap_unordered(f,[(w,s) for s in range(400) for w in WINS]) if r]; R.sort(key=lambda r:-r[0]); pickle.dump(R,open(out,'wb')); print(len(R),'%.0f s'%(time.time()-T0))
    for w in WINS:
        Z=[r for r in R if r[3]==w]; print(w,len(Z),[round(r[0]) for r in Z[:8]])
        for r in Z[:2]: print(show(r[4],r[2]))
