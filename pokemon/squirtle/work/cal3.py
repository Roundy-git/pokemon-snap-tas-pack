from bm import *
VL.imgq.restype=fl; X=[]; P=glob.glob('xh/*.p'); random.seed(3); random.shuffle(P)
for f in P[:60]:
    q=pickle.load(open(f,'rb')); w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; y=fin(w,q[1],q[2])
    a,b=fl(),fl(); e=eye(y); v=VL.imgq(C.byref(y),(fl*3)(*e),0,C.byref(a),C.byref(b)); s,m=scene(y); r=max((fast(s,e,at_of(e,a.value+da,b.value+db),m) for da in(-.04,-.02,0,.02,.04) for db in(-.03,0,.03)),key=lambda r:r.total); X.append((v,r.total,q[4])); 
    if abs(v-r.total)>250: print(round(v),sd(r),r.total,q[4],round(a.value,2),round(b.value,2),dsc(y))
X=np.array(X); print(len(X),np.corrcoef(X.T).round(2),np.abs(X[:,0]-X[:,1]).mean(), np.median(X[:,0]-X[:,1]))
