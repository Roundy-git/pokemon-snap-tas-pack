from bm import *
VL.imgq.restype=fl; X=[]
for f in random.sample(glob.glob('bp1/*.p'),60)+random.sample(glob.glob('pl_c/*.p'),20):
    q=pickle.load(open(f,'rb'))
    if 'bp1' in f:
        w=ldb(q[2]); R=rolled(w,170,1.17); t,z=random.choice(R); y=nview(w,z)
    else:
        w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; y=fin(w,q[1],q[2])
        if not all(v.an==9 for v in y.v if v.st>=EMG): continue
    a,b=fl(),fl(); e=eye(y); v=VL.imgq(C.byref(y),(fl*3)(*e),0,C.byref(a),C.byref(b)); s,m=scene(y); r=fast(s,e,at_of(e,a.value,b.value),m); bb=shot(y)[0] if len(X)<30 else 0; X.append((v,r.total)); 
    if len(X)<30: print(round(v),r.total,'best',bb)
X=np.array(X); print(len(X),np.corrcoef(X.T)[0,1],np.abs(X[:,0]-X[:,1]).mean(), np.median(X[:,0]-X[:,1]))
