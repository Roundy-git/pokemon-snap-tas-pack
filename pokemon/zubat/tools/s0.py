from lib import *
import pickle,math
e=Biz('s0',secs=300); menu(e,4)
L=[]
def cam():
    c=e.w(0x80382C30); return [e.rf(c+0x3c+4*i) for i in range(6)] if c>>24==0x80 else None
while e.n<1000:
    e.step(); T=e.w(0x80040CF4); b=e.w(0x80366BAC)
    if e.n in(240,260,280,300): e.save('/srv/bz/w/c%d.State'%e.n)
    if e.n%60==0 and e.n>=240: e.shot('/srv/bz/w/s%d.png'%e.n)
    if e.n>240 and b>>24==0x80:
        L.append((e.n,T,e.rf(0x80366BA4),[e.rf(0x80366BB0+4*i) for i in range(3)],cam(),[{k:z[k] for k in('beh','x','y','z','yaw','at','fl')} for z in pokes(e)]))
pickle.dump(L,open('s0.p','wb'))
for x in L[::20]: print(x[0],x[1],round(x[2],4),[round(c) for c in x[4]] if x[4] else 0,[(z['beh'],round(z['x']),round(z['y']),round(z['z']),z['fl']) for z in x[5]])
e.close()
