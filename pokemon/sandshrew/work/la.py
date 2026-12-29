# la.py startworld tag secs init(bm_X.p|la_X.p) T0 : anneal the whole lure
from bm import *
C.c_float.in_dll(VL,'EW').value=float(os.environ.get('EW',3))
VL.lanneal.restype=fl
def lan(a):
    b,R,secs,seed,T,stall,m0,mc,tc=a; w=ldb(b); C.c_float.in_dll(VL,'M0').value=m0; C.c_float.in_dll(VL,'MCOST').value=mc; C.c_float.in_dll(VL,'TCOST').value=tc
    A=(Act*20)(*[Act(*x) for x in R]); n=it(len(R)); ev=it(); s=VL.lanneal(co.c,C.byref(w),A,C.byref(n),C.c_double(secs),C.c_ulonglong(seed),fl(T),fl(GX),fl(GZ),stall,C.byref(ev)); return s,[AT(A[i]) for i in range(n.value)],ev.value
def pos(w,R):
    z=cpw(w); A=(Act*len(R))(*[Act(*a) for a in R])
    for a in A: VL.doact(co.c,C.byref(z),C.byref(a))
    return z
if __name__=='__main__':
    s,tag,secs,init,T=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4],float(sys.argv[5]); w=ldb(open(s,'rb').read()); w.nrand=0; w.step=0; b=bytes(w)
    I=pickle.load(open(init,'rb')); I=[x[2] for x in I] if init.startswith('bm') else [x[1] for x in I]; P=mp.Pool(4); mc=float(os.environ.get('MCOST',50000)); tc=float(os.environ.get('TCOST',.2)); 
    O=P.map(lan,[(b,I[-40+i] if init.startswith('bm') else I[i%len(I)],secs,int(time.time())%9999*10+i,T,9,w.c.m,mc,tc) for i in range(4)],1); O.sort(key=lambda q:q[0]); pickle.dump(O,open('la_%s.p'%tag,'wb'))
    for o in O:
        z=pos(w,o[1]); print(round(o[0]),'ev',o[2],'n',len(o[1]),show(z)[:16],'step',z.step,'nr',z.nrand,[(SN[v.st],round(v.x),round(v.z)) for v in (z.v[4],z.v[5])],[(round(z.it[k].pos[0]),round(z.it[k].pos[2])) for k in range(8) if z.it[k].state>0],flush=True)
