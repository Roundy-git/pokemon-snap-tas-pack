from sq2 import *
C.qstest.restype=d_; C.qstest.argtypes=[dp,d_,d_]
for s,t,v,u,b in pickle.load(open('sq2_a4.p','rb'))[2][:3]:
    print(round(s),round(t),'qs at best cam',round(C.qstest(P_(b),v[0],v[1])),b[:2]); w=v.copy()
    for p in np.arange(-.05,.3,.05): w[4]=p; o=sc(w); print('%.2f'%p,round(o[0]),o[1].tolist())
print()
for f in('a4','a1'):
  for s,t,v,u,b in pickle.load(open('sq2_%s.p'%f,'rb'))[2]:
    r=[]
    for p in(.07,.09,.11): C.setpio.argtypes=[d_]; C.setpio(p); r.append(round(C.qstest(P_(b),v[0],v[1])))
    print(round(t),r)
