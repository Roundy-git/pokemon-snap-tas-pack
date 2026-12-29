from bm import *
VL.imgq.restype=fl; P=glob.glob('pl_c/*.p')+glob.glob('xa/*.p'); random.seed(3); random.shuffle(P); DC=(fl*5).in_dll(VL,'DC'); DT=(fl*5).in_dll(VL,'DT')
for f in P[:14]:
    q=pickle.load(open(f,'rb')); w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; y=fin(w,q[1],q[2])
    for v in y.v: v.at=near(v.an,v.at) if v.an in AV else v.at
    a,b=fl(),fl(); e=eye(y); VL.dbg(1); v=VL.imgq(C.byref(y),(fl*3)(*e),0,C.byref(a),C.byref(b)); s,m=scene(y); r=fast(s,e,at_of(e,a.value,b.value),m); VL.dbg(2); VL.imgq(C.byref(y),(fl*3)(*e),0,C.byref(a),C.byref(b))
    print(round(v),r.total,[(SN[u.st],u.an,u.at,int(DC[k]),r.clr[k],int(DT[k]),r.tot[k]) for k,u in enumerate([u for u in y.v if u.st>=EMG])])
