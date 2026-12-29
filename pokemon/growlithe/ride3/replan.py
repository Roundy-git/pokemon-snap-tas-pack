# replan.py state secs : improve the rest of the plan from the real state (outlines first, then the picture)
from s3 import *
def job(a):
    b,A,di,bt,secs,sd,T=a; w=wb(b); t0=time.time(); rg=random.Random(sd); AL.setcb(CT_()); C.c_float.in_dll(AL,'GAP').value=150; r=(-1e9,A,di,bt,0)
    fx=int(sd%4==0 or len(A)<2)
    q=anneal(w,A,3,di,secs*.4,sd,T,1,fx); q=anneal(w,q[1],3,q[2],secs*.12,sd+7,20,1,1)
    AL.setcb(KEEP); q=anneal(w,q[1] if q[0]>-1200 else A,3,q[2] if q[0]>-1200 else di,secs*.45,sd+9,15,1,1); AL.setcb(CT_())
    L,z=steps(w,*q[1:4]); 
    if z.nrand: return 0,q,None
    g=geo2(z); return val(z,g[1],g[2],True)[0],q,(z.step-w.step,P(z),dsc(z))
if __name__=='__main__':
    n,secs=sys.argv[1],float(sys.argv[2]); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open('rest_%s.p'%n,'rb')); L,z=steps(w,*r[1:4]); g=geo2(z); print('now',val(z,g[1],g[2],True)[0],g[3:],z.nrand,dsc(z)); b=bytes(w)
    with mp.Pool(4) as p: R=p.map(job,[(b,r[1],r[2],r[3],secs,int(time.time())%9999*10+s,(8,30,80,200)[s%4]) for s in range(4)],1)
    R.sort(key=lambda q:-q[0]); print([round(q[0]) for q in R]); q=R[0]; print(q)
    if len(sys.argv)<4 or q[0]>float(sys.argv[3]): pickle.dump(tuple(q[1][:4]),open('rest_%s.p'%n,'wb'))
