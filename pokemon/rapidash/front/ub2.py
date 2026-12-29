from rs2 import *; import time
from multiprocessing import Pool
# ub2.py out secs seedbase [infile]: broad (no infile) or polish
L.setshp.argtypes=[ct.c_double]; L.settp.argtypes=[ct.c_double]; T0=time.time(); TL=float(sys.argv[2]); SB=int(sys.argv[3])
WIN=[(a,a+.12) for a in np.arange(.3,1.88,.08)]
def su(): L.setsyn(0); L.setshp(0.); L.setmind(60.); L.setanm(1<<5,63,0)
def f(j):
    w,a,s=j
    if time.time()-T0>TL: return None
    su(); lo,hi=[min(int(np.searchsorted(PR,x)),len(PR)-2) for x in WIN[w]]; L.settp(40.); v,x,q=anneal(a,7,lo,hi,1500,SB+s*1000+w*7+a+1); return v,x,a,w,q
def g(r):
    if time.time()-T0>TL: return r
    su(); w=r[3]; lo,hi=[min(int(np.searchsorted(PR,x)),len(PR)-2) for x in WIN[w]]; b=r
    for n in range(4): L.settp([20.,10.,25.,5.][n]); v,x,q=anneal(r[2],7,lo,hi,1500,SB+n*31+int(r[0]*10)%997,np.array(b[4])); b=max(b,(v,x,r[2],w,q),key=lambda t:t[0])
    return b
if __name__=='__main__':
    P=Pool(4)
    if len(sys.argv)>4:
        I=[r for fn in sys.argv[4].split(',') for r in pickle.load(open(fn,'rb'))]; I.sort(key=lambda r:-r[0]); c={}; J=[]
        for r in I:
            if c.setdefault(r[3],0)<int(sys.argv[5]): c[r[3]]+=1; J.append(r)
        J.sort(key=lambda r:-r[0]); R=P.map(g,J,chunksize=1)
    else: R=[r for r in P.imap_unordered(f,[(w,a,s) for s in range(50) for w in range(len(WIN)) for a in range(3)]) if r]
    R.sort(key=lambda r:-r[0]); pickle.dump(R,open(sys.argv[1],'wb')); print(len(R),'%.0f s'%(time.time()-T0))
    for w in range(len(WIN)): print('%.2f-%.2f'%WIN[w],[round(r[0]) for r in R if r[3]==w][:7])
