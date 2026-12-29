from S import *
from geo import *
import multiprocessing as mp, os
CY=pickle.load(open('/srv/st/cyt.p','rb')); C.init(buf); C.setcy((d_*94)(*CY),(ct.c_int*94)(*[ID[(0,t)] for t in range(94)]))
C.run.restype=C.ev.restype=d_; C.run.argtypes=[ct.c_uint64,d_,dp,dp,dp,ip,ip]; C.setlat.argtypes=[d_]*2; C.gg.argtypes=[d_,d_,dp]; C.setsep.argtypes=[d_]
def gnd(x,z): o=(d_*4)(); t=C.gg(x,z,o); return t,o[0]
def spots(blk,maxlv=3):
    """(m, line, lv, wrong pos, true pos, |jump|)"""
    out=[]
    for j in(0,1):
        d=BL[blk]['D'][j]; n=W(d)&0xffff; pp=W(d+0x10); sf=W(d+0x14); dur=F(d+0xc); pt=W(d+8)
        def spd(x,c): return math.sqrt(max(0,c[0]*x**4+c[1]*x**3+c[2]*x*x+c[3]*x+c[4]))
        def integ(s,e,c): st=(e-s)/8; return (spd(s,c)+sum((4 if i%2==0 else 2)*spd(s+st*(i-1),c) for i in range(2,9))+spd(e,c))*st/3
        g=np.linspace(0,1,4001); vv=np.array([val(blk,j,x) for x in g])
        for s in range(n-1):
            c=[F(sf+20*s+4*i) for i in range(5)]; tot=(F(pp+4*s+4)-F(pp+4*s))*dur
            def rec(lo,hi,base,lv):
                m=(lo+hi)/2; i1=integ(lo,m,c); t=base+2*i1; par=t/dur+F(pp+4*s)
                if par<1 and t<tot:
                    T=(J(blk,j,f32(par+3e-5))+J(blk,j,f32(par-3e-5)))/2
                    u=1-m; w=[u**3/6,(3*m**3-6*m*m+4)/6,(3*(m*m-m**3+m)+1)/6,m**3/6]; X=np.array([sum(w[a]*F(pt+12*(s+a)+4*k) for a in range(4))+BL[blk]['off'][k] for k in range(3)])
                    out.append((float(np.interp(par,vv,g)),j,lv,X,T,float(np.linalg.norm(X-T)),par))
                if lv<maxlv: rec(lo,m,base,lv+1); rec(m,hi,base+i1,lv+1)
            rec(0,1,0,1)
    return sorted(out,key=lambda a:a[0])
def arr(blk,sp):
    m,j=sp[0],sp[1]; o=J(blk,1-j,f32(val(blk,1-j,m))); a=[None,None]; b_=[None,None]; a[j]=sp[3]; b_[j]=sp[4]; a[1-j]=b_[1-j]=o; return np.array(a).ravel(),np.array(b_).ravel()
def setsp(blk,sp): a,b_=arr(blk,sp); C.setspot((d_*6)(*a),(d_*6)(*b_))
def job(a):
    blk,sp,seed,secs,mode=a; setsp(blk,sp); C.setmode(mode); v=(d_*18)(); E=(d_*3)(); D=(d_*12)(); o=(ct.c_int*15)(); mi=ct.c_int()
    s=C.run(seed,secs,v,E,D,o,ct.byref(mi)); return s,blk,sp,list(v),list(E),list(D),list(o),mi.value
