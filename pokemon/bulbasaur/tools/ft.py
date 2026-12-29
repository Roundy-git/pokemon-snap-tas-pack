from sq2 import *; import time,glob
t=time.time(); C.mkspr(); print('mk',time.time()-t); C.fstest.restype=d_; C.fstest.argtypes=[dp]+[d_]*5; X=[]
o=(ct.c_ubyte*3072)(); print(C.sprget(9,2,0,o)); g=np.array(o).reshape(64,48).T
print('\n'.join(''.join('#' if v else '.' for v in r) for r in g[::3]))
for f in('a4','a1','a4b','a4c'):
  for s,t,v,u,b in pickle.load(open('sq2_%s.p'%f,'rb'))[2]:
    if v is None: continue
    r=max((C.fstest(P_(b),v[0],v[1],v[2],p,y),p,y) for p in(.03,.06,.09,.12) for y in(-.04,0,.04)); X.append((t,r[0])); print(round(t),round(r[0]),r[1:],end=' | ')
X=np.array(X); print((X[:,0]-X[:,1]).mean(),(X[:,0]-X[:,1]).std()); t=time.time()
for i in range(2000): C.fstest(P_(b),v[0],v[1],v[2],.09,0)
print('us',(time.time()-t)/2000*1e6)
