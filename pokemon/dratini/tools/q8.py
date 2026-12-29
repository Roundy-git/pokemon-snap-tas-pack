from ctl import *; from dr import prun, look
k=int(sys.argv[1]); e=Biz('p%d'%k); f='/srv/bz/w/c_%s.State'%sys.argv[6+k]
for _ in range(10): e.step()
def pl(TT,TC,yt,pt,Yp,Pp): return dict(ev=[(3046,'A'),(TC,'C_Right'),(TT,'A')],yaw=lambda T: None if T<3080 else (yt if T<TT+4 else yt+(Yp-yt)*min(1,(T-TT-4)/80)),pit=lambda T: None if T<3080 else (pt+.003 if T<3124 else pt) if T<TT+4 else pt+(Pp-pt)*min(1,(T-TT-4)/60))
TT,yt,pt,Yp,Pp=eval(sys.argv[2])[k]; P0=pl(TT,3056,yt,pt,Yp,Pp); e.load(f); e.step()
L=drive(e,P0['ev'],3268,P0['yaw'],P0['pit'],Z=3246,cap=60); sv='/srv/bz/w/q8_%s.State'%sys.argv[3+k]; e.save(sv)
S=full(e); print(k,S['T'],[round(q,4) for q in S['v']],S['dr'],flush=True); PH=[];K=[]
print(k,'yaw',math.degrees(e.rf(e.w(e.w(OB+0x48)+0x4c)+0x20))%360)
for d in range(6,11):
    e.load(sv); 
    for i in range(d): e.step('Z')
    T=e.w(0x80040CF4)
    for i in range(3): e.step('Z A')
    for i in range(6): e.step('Z')
    ph=e.rd(0x800B0598,0x3a0); PH.append(ph); K.append((d,T))
pickle.dump((K,PH),open('q8_%s.p'%sys.argv[3+k],'wb')); e.close()
def fix(p):
    sl=[p[0x20+24*i:0x38+24*i] for i in range(12)]; 
    z=[i for i in range(2) if math.dist(struct.unpack('>3f',sl[i][8:20]),(-5568.94,-199.5,40.86))>1]; i=z[0] if z else 0
    if i: sl[0],sl[i]=sl[i],sl[0]
    return p[:0x20]+b''.join(sl)+p[0x20+24*12:]
F=[fix(p) for p in PH]
for (d,T),p,r in zip(K,F,prun(F,n=3)): print(k,d,T,r['score'],r['same'],r['clr'][:2],[round(q,4) for q in look(p)[1:]],['%.1f'%struct.unpack('>f',p[0x24+24*i:0x28+24*i]) for i in(0,1)],flush=True)
