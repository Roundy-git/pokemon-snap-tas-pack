from ph1 import *
e=Biz('cal',secs=400); e.step(); e.load('/srv/bz/w/b78.State'); e.log=[]; e.step(); L=[]; thr={}
def items(link):
    o=e.w(0x8004A9E8+4*link); r=[]; n=0
    while o and n<12: n+=1; d=e.w(o+0x48); r.append((o,[round(e.rf(d+0x1c+4*i),2) for i in range(3)],e.w(o+0x50)&1)); o=e.w(o+4)
    return r
seen=set(); i=0
while i<1100:
    T=e.w(0x80040CF4); b=e.w(0x80366BAC); bi=e.w(b); p=e.rf(0x80366BA4); c=cam(e); Z=pokes(e)
    L.append(dict(T=T,b=bi,p=p,P=[e.rf(0x80366BB0+4*k) for k in range(3)],c=c,D=e.w(0x80040CF8),Z=[(z['beh'],z['u'],z['x'],z['y'],z['z'],z['yaw'],z['at'],z['fl'],[e.rf(z['u']+0x34+4*k) for k in range(16)]) for z in Z if z['beh'] in(4,5)],I={l:items(l) for l in(4,5,6)}))
    for z in Z:
        k=(z['u']);
        if z['beh'] in(4,5) and not z['fl'] and k not in seen: seen.add(k); print('spawn',z['beh'],round(z['y']),'T',T,'i',i,'p',round(p,5),'at',z['at'],flush=True)
    b=''
    if len(seen)==3 and i%50==0: b='A' if (i//50)%2 else 'B'; print('throw',i,T,b)
    if len(seen)==3 and i%50==1: b='A' if (i//50)%2 else 'B'
    e.step(b); i+=1
    if len(seen)==3 and i>1000: break
pickle.dump(L,open('cal.p','wb')); e.close()
