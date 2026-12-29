from plan import *
e=Biz('h0',secs=100); e.step(); e.load('/srv/st/B3.State'); e.c={}; T0=e.w(0x80040CF4); z=b3(); L=[]; k=0; n=0; I=[]
P=[]; q=cpy(z)
for i in range(400): P.append((q.m,q.eye[1])); co.step(q,0x10,0,0)
P=np.array(P); last=None
while True:
    e.step('R'); I.append(('R',0,0)); T=e.w(0x80040CF4); c=raw(e); j=int(np.argmin(abs(P[:,0]-c['p']))); d=T-T0-j
    if d!=last: print('frame',len(I),'T',T-T0,'cart steps',j,'lost',d,'p',c['p'],P[j][0]); last=d
    if c['p']>.235 and T%2==0: break
print(T,c,'eye sim',P[j]); e.save('/srv/st/H0.State'); pickle.dump((T-T0,d),open('/srv/st/H0.z','wb')); pickle.dump(I,open('/srv/st/H0.inp','wb'))
import plan; zz=plan._H0(); co.step(zz,0x10,0,0); print(zz.m,zz.eye[:])
e.step('R'); print(raw(e)); e.step('R'); print(raw(e)); e.close()
