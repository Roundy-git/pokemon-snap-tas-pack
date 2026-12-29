import sys; from cm import *; import multiprocessing as mp
from rd import modes,texs,p as P_
PL=C.CDLL('/srv/bu/libpa.so'); PL.panneal.restype=F; PL.pe_eval.restype=F
class Mn(C.Structure): _fields_=[(k,F) for k in 'x y z yaw'.split()]+[('a',I),('t',I)]
class Ps(C.Structure): _fields_=[('e',I)]+[(k,F) for k in 'b yaw pit ax az'.split()]+[('m',Mn*4)]
class Cf(C.Structure): _fields_=[(k,I) for k in 'n mode j2 ne'.split()]+[('H',F),('sep',F),('E',C.c_void_p)]
def loadposes(anims=range(10),LB=PL):
    q0=pickle.load(open('/srv/sim/cache/pose_1_9_105.pkl','rb')); v=np.ascontiguousarray(q0['verts'].astype(np.int32)); t=np.ascontiguousarray(q0['tris'].astype(np.int32)); mo=modes(q0['info']); cu=np.array([mo[i].flags&3 for i in t[:,3]],np.int32); LB._k=(v,t,cu); LB.pe_mesh(P_(v),len(v),P_(t),len(t),P_(cu)); LB.pe_eps.argtypes=[F]; bad=[]
    for f in os.listdir('/srv/sim/cache'):
        g=re.match(r'pose_1_(\d+)_([\d.]+)\.pkl',f)
        if not g or int(g[1]) not in anims or float(g[2])%1: continue
        q=pickle.load(open('/srv/sim/cache/'+f,'rb'))
        if not(q['verts'].shape==v.shape and (q['verts']==v).all() and (q['tris'][:,:3]==t[:,:3]).all()): bad.append(f); continue
        m=np.ascontiguousarray(q['mats'].astype(np.int32)); LB.pe_pose(int(g[1]),int(float(g[2])),P_(m))
    return bad
_ct=np.load('/srv/rv/ct.npy'); PL.setct(_ct.ctypes.data_as(C.c_void_p)); bad=loadposes(); I.in_dll(PL,'XA').value=int(os.environ.get('XA','0')); 
if bad: print('BAD',len(bad),bad[:5])
def EE(a=.12,b=.58,c=.0,d=.45): return np.ascontiguousarray(RD[(RD[:,3]>=a)&(RD[:,3]<=b)&(RD[:,4]>=c)&(RD[:,4]<=d)].astype(np.float32))
def full(s,E,n=3):
    """same picture with scenery, red dot rule on. -> (total, res, mons, eye)"""
    e=E[s.e]; eye=(float(e[0]),100+s.b,float(e[2])); M=[dict(id=1,anim=m.a,time=float(m.t),pose=99 if m.a==9 else 0,pos=(m.x,m.y,m.z),yaw=m.yaw%6.283185) for m in s.m[:n]]
    if not CELLS: setcells(sorted({(int(round(q[0]/200)*200),100,int(round(q[2]/200)*200)) for q in E}))
    sc,m=compose('river',1,M,eye); q=fast(sc,eye,at_of(eye,s.yaw,s.pit),m); return q.total,q,M,eye,sc,m
def job(a):
    sd,secs,N,cf,er=a; E=EE(*er); f=Cf(*cf,E.ctypes.data); f.ne=len(E); b=Ps(); nr=I(); v=PL.panneal(co.c,C.byref(f),C.byref(b),C.c_double(secs),C.c_ulonglong(sd),N,C.byref(nr),None); o=(I*10)(); PL.pscore(co.c,C.byref(f),C.byref(b),o); return v,nr.value,o[:],bytes(b),er,cf
def show(r):
    v,nr,o,b,er,cf=r; s=Ps.from_buffer_copy(b); E=EE(*er); q=full(s,E,cf[0]); e=E[s.e]; print('c%.0f full %d size%d same%d clr%s tot%s | %s | m%.3f cp%.2f b%.0f yaw%.2f pit%.2f d%s runs%d'%(v,q[0],q[1].size,q[1].same,list(q[1].clr)[:cf[0]],list(q[1].tot)[:cf[0]],' '.join('%s%d'%('idle idl2 idl3 walk R pest hit lie getup E'.split()[m.a],m.t) for m in s.m[:cf[0]]),e[3],e[4],s.b,s.yaw,s.pit,[round(math.hypot(m.x-e[0],m.z-e[2])) for m in s.m[:cf[0]]],nr),flush=True)
if __name__=='__main__':
    secs=float(sys.argv[1]); N=int(sys.argv[2]); J=[]
    for i,cf in enumerate(eval(sys.argv[3])): J+=[(100*i+k+int(sys.argv[4]) if len(sys.argv)>4 else 100*i+k,secs,N,cf,(.12,.58,0,.45)) for k in range(8)]
    with mp.Pool(4) as p: R=p.map(job,J,1)
    k=0
    for cf in eval(sys.argv[3]): 
        q=sorted(R[k:k+8],key=lambda r:-r[0]); k+=8; print('==',cf); [show(r) for r in q[:3]]
    pickle.dump(R,open('pa_last.p','wb'))
