from drv import *
from lp import L as LP
P=LP('fin','/srv/bz/w/Fb_7.State',80); C=[]
for k in 'abc':
    i0=len(pickle.load(open('F%s_7.p'%k,'rb'))[0]); q=pickle.load(open('cl_L%s_1.p'%k,'rb')); seen=[]
    for c in q:
        if any(abs(c[0]-s)<1.5 for s in seen): continue
        seen.append(c[0]); C.append((c[0],k,i0,c))
        if len(seen)>3: break
C.sort(key=lambda c:-c[0])
for n,(v,k,i0,c) in enumerate(C[:6]):
    P.e.load('/srv/bz/w/F%s_7.State'%k)
    for x in c[3][i0:]: P.e.step(*x)
    P.e.save('/srv/bz/w/G%d_8.State'%n); s=np.frombuffer(c[2],cr.SM).copy(); f=final(s,[]); pickle.dump((c[3],c[4],[],v,c[2]),open('G%d_8.p'%n,'wb')); print('G%d_8'%n,k,round(v),'photo T',f[2][0],'p',round(f[2][1],4),'aim',np.round(f[2][2][1:3],3),flush=True)
P.e.close()
