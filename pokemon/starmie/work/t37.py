from B import *
import pickle,time,random
import numpy as np
from sq9 import seqof
from t5 import spin
w=int(sys.argv[1]); b,(P,r,j,gp,sp,k0)=pickle.load(open('pick2.p','rb'))[0]; J={1:245,2:362,3:368}; base=68+P[0]; PT1=pickle.load(open('path32.p','rb'))[1]
e=Biz('t37_%d'%w,secs=80); e.step(); t0=time.time(); wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi
q=seqof(*P); e.load('/srv/bz/w/M8000.State')
for i in range(base+170): e.step(*(q[i] if i<base else ('R' if i-base>=P[1] else '',0,0)))
e.save('/srv/bz/w/S%d.State'%w); pre=[(q[i] if i<base else ('R' if i-base>=P[1] else '',0,0)) for i in range(base+170)]
for m in range(w,24,4):
    if time.time()-t0>58: break
    on=set(range(290,290+m)); off=(set(range(J[2]-r-1-m,J[2]-1))-on)|set(range(J[3]-1-j,J[3]-1))|set(range(J[3]+3,2000))
    e.load('/srv/bz/w/S%d.State'%w); seq=list(pre); s0={}; h=[]
    for n in range(170,J[3]+12):
        x=('C_Right' if n==255 else 'R' if n not in off else '',0,0); e.step(*x); seq.append(x)
        if n in(246,247,248) or n>358:
            s={k[1]:v for k,v in stars(e).items() if k[0]==121}
            for k in(1,2,3):
                if k in s and s[k]['fl']==0 and k not in s0: s0[k]=s[k]['yaw']
            if 1 in s: h.append((n,s[1]['yaw'],s[1]['p']))
    n,y1,p1=h[-1]; n0,y0,p0=h[3]; i1=int(np.linalg.norm(PT1-np.array(p1),axis=1).argmin()); i0=int(np.linalg.norm(PT1-np.array(p0),axis=1).argmin()); rt=(wr(y1-h[-2][1])) ; dn=int(np.linalg.norm(PT1-np.array(h[-2][2]),axis=1).argmin()); rt=rt/max(1,i1-dn)
    Y=y1+rt*(320-i1); ey=np.array([11387,-7090.8,19609.5]); d1=float(wr(Y-np.arctan2(*(ey-PT1[320])[[0,2]])))
    err=[round(float(min(abs(wr(s0[k]-sp[k-1][1]-z*sp[k-1][0])) for z in(0,1))),3) for k in(2,3)]
    e.save('/srv/bz/w/T%d.State'%m); pickle.dump((seq,d1,err),open('T%d.p'%m,'wb')); print(m,'S1 facing',round(d1,2),'err S2,S3',err,'x',round(cart(e)['eye'][0]),flush=True)
e.close()
