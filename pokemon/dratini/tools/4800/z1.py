from ctl import *; import ctl; from dr import prun, look; import numpy as np
k=int(sys.argv[1]); TZ,Yp,Pp,DS=eval(sys.argv[2])[k]; e=Biz('p%d'%k); e.load('/srv/bz/w/G.State'); n1=len(e.log); ctl.GN=900; ctl.KD=2.5e-4/8
S=st(e); T0=S['T']; v0,p0=view(S)
yw=lambda T: float(np.interp(T,[T0,7690],[v0,Yp])); pi=lambda T: float(np.interp(T,[T0,7690],[p0,Pp]))
L=drive(e,[],TZ+3,yw,pi,Z=TZ,cap=60); sv='/srv/bz/w/z1_%d.State'%k; e.save(sv); lg=e.log[n1:]; S=st(e); print(k,S['T'],[round(q,4) for q in view(S)],flush=True); PH=[];K=[];LG=[]
for d in DS:
    e.load(sv); m=len(e.log)
    for i in range(d): e.step('Z')
    T=e.w(0x80040CF4)
    for i in range(3): e.step('Z A')
    for i in range(6): e.step('Z')
    PH.append(e.rd(0x800B0598,0x3a0)); K.append((d,T)); LG.append(lg+e.log[m:])
e.close()
def fix(p):
    sl=[p[0x20+24*i:0x38+24*i] for i in range(12)]; i=[i for i in range(2) if math.dist(struct.unpack('>3f',sl[i][8:20]),(-5568.94,-199.5,40.86))>1][0]
    if i: sl[0],sl[i]=sl[i],sl[0]
    return p[:0x20]+b''.join(sl)+p[0x20+24*12:]
F=[fix(p) for p in PH]; R=prun(F,n=2)
for (d,T),p,r in zip(K,F,R): print(k,d,T,r['score'],r['same'],r['clr'][:2],[round(q,4) for q in look(p)[1:]],[round(q,1) for q in look(p)[0]],['%.1f'%struct.unpack('>f',p[0x24+24*i:0x28+24*i]) for i in(0,1)],flush=True)
pickle.dump((K,PH,F,LG,R),open('z1_%d.p'%k,'wb'))
