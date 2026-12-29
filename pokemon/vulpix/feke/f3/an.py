from lure import *
AL=C.CDLL('/srv/v/liban3.so'); AL.init(co.c,C.byref(_q)) if '_q' in globals() else AL.init(co.c,C.byref(St()))
class Act(C.Structure): _fields_=[(k,C.c_int) for k in 'cnxykrw']
AL.spinit(); AL.spc(); AL.setc(co.c); AL.anneal.restype=C.c_float; AL.guess.restype=C.c_float
def anneal(w,n=8,acts=None,secs=20,seed=1,T0=250,fixn=0):
    A=(Act*14)(); na=C.c_int(0); bt=C.c_int(); ev=C.c_int()
    if acts:
        for i,a in enumerate(acts): A[i]=Act(*a)
        na.value=len(acts)
    b=AL.anneal(co.c,C.byref(w),n,A,C.byref(na),C.c_double(secs),C.c_ulonglong(seed),C.c_float(T0),C.byref(bt),fixn,C.byref(ev))
    return b,[tuple(getattr(A[i],k) for k in 'cnxykrw') for i in range(na.value)],bt.value,ev.value
def replay(w,acts,bt):
    z=cpw(w)
    for a in acts: AL.doact(co.c,C.byref(z),C.byref(Act(*a)))
    run(z,[(0,bt,0,0)]); return z
def desc(z):
    o=(C.c_float*12)(); g=AL.guess(C.byref(z),o); e=z.c.eye
    return 'guess %d V %s clr %s/%s main %d q %.3f nrand %d | '%(g,[round(v) for v in o[:3]],[round(v) for v in o[4:7]],[round(v) for v in o[7:10]],o[3],q(z),z.nrand)+' '.join('%s d%d t%d'%(SN[v.st],math.hypot(v.x-e[0],v.z-e[2]),round(math.degrees((v.yaw-math.atan2(v.x-e[0],v.z-e[2]))%6.2832))) for v in z.v)
if __name__=='__main__':
    wf=sys.argv[1]; seed=int(sys.argv[2]); secs=float(sys.argv[3]); n=int(sys.argv[4]); per=float(sys.argv[5]); w=ldw(wf); w.nrand=0; O=[]; t0=time.time(); k=0
    while time.time()-t0<secs-per*.8:
        k+=1; r=anneal(w,n,None,per,seed*1000+k); O.append(r); print(seed,k,round(r[0]),'n',len(r[1]),'bt',r[2],'ev',r[3],desc(replay(w,r[1],r[2])),flush=True)
    O.sort(key=lambda r:-r[0]); pickle.dump(O,open('an_%s_%d.p'%(wf[2:-2],seed),'wb')); print(O[0])
