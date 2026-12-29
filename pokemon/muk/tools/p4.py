from c3 import *
import ctypes as ct
dd=ct.c_double; dpp=ct.POINTER(dd)
class P4(P3):
    """beam search in C; per turn: R on the C press or not, then 0..nmax-1 free steps with R"""
    N=0
    def __init__(p,c,W=2000,H=13,nmax=4,lamr=2.,lamn=25.,wt=None,free=0):
        P3.__init__(p,c,wt=wt,free=free); P4.N+=1; import shutil; f='/tmp/m/pl_%d_%d.so'%(os.getpid(),P4.N); shutil.copy('/tmp/m/libpl.so',f); p.L=ct.CDLL(f); os.remove(f)
        L=p.L; L.ini(b'/tmp/m/ram.bin'); L.setw.argtypes=[ct.c_int,ct.c_char_p,dd,dd,ct.c_int,ct.c_int,dd,ct.c_int,ct.c_int,dd,dd,ct.c_int,dd]; L.plan.argtypes=[ct.c_int,ct.POINTER(ct.c_int),dpp,ct.c_int,ct.c_uint32,ct.c_int,ct.c_int,ct.c_int,ct.c_int,dd,dd,dpp]
        p.W,p.H,p.nmax,p.lamr,p.lamn=W,H,nmax,lamr,lamn; p.kk=None
    def setw(p,bs):
        k=tuple((b,p.c.mk.get(b,0),p.c.goals[b]) for b in bs)
        if k==p.kk: return
        p.kk=k
        for i,b in enumerate(bs):
            g=p.c.gw(b); p.L.setw(i,g.fn,g.box[0],g.box[2],g.W,g.H,10.,60,g.seg,g.R,g.turn,g.idl,p.wt.get(b,1.))
    def plan(p):
        c=p.c; bs=[b for b in c.goals if b in c.st and c.st[b][0]<2 and b in c.P]
        if not bs: return (0,),0
        p.setw(bs); cu=[p.cur(b) for b in bs]; x=dd(); T0=c.T()
        a=p.L.plan(len(bs),(ct.c_int*len(bs))(*[max(T0+1,int(t)) for t,_ in cu]),(dd*(3*len(bs)))(*[v for _,q in cu for v in q]),T0,c.e.w(SEED),p.W,p.H,p.nmax,p.free,p.lamr,p.lamn,ct.byref(x))
        return (a,),x.value
    def turn(p,a):
        """16 game ticks (not input frames: the game lags in block 1), R only until the press is taken"""
        c=p.c; r,n=a&1,a>>1; T0=c.T(); b=({1:'C_Left',2:'C_Left',0:'C_Right',3:'C_Left'} if c.pair!='R' else {2:'C_Right',3:'C_Left',1:'C_Right',0:'C_Right'}).get(c.e.w(0x80382BFC),'C_Left'); k=0; dy=(-math.pi,-math.pi/2,0.,math.pi/2)
        done=lambda: abs(c.e.rf(0x80382CD0)-dy[c.e.w(0x80382BFC)&3])<1e-3 and abs(c.e.rf(0x80382CCC))<1e-6
        while c.T()<T0+16 or not done():
            d=c.T()-T0; c.step((b+(' R' if r else '')) if d<2 else '',raw=True); k+=1
            if k>40: break
        for i in range(n):
            t=c.T()
            while c.T()==t: c.step('R',raw=True)
        c.pend=int(bool(r or n))
        for i in range(p.free): c.step(raw=True); c.pend=0
