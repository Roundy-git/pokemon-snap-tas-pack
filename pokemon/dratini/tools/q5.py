from ctl import *
k=int(sys.argv[1]); e=Biz('p%d'%k); f='/srv/bz/w/c_%s.State'%sys.argv[3]
for _ in range(10): e.step()
def pl(TT,TC,yt,pt,Yp,Pp): return dict(ev=[(3046,'A'),(TC,'C_Right'),(TT,'A')],yaw=lambda T: None if T<3080 else (yt if T<TT+4 else yt+(Yp-yt)*min(1,(T-TT-4)/80)),pit=lambda T: None if T<3080 else pt if T<TT+4 else Pp)
TT,yt,pt,Yp,Pp=eval(sys.argv[2])[k]; P0=pl(TT,3056,yt,pt,Yp,Pp); e.load(f); e.step()
L=drive(e,P0['ev'],3268,P0['yaw'],P0['pit'],Z=3246,cap=60)
e.save('/srv/bz/w/q5_%d.State'%k); R=[]
while e.w(0x80040CF4)<3284:
    e.step('Z'); S=full(e); R.append(S)
    if not R[1:] or R[-2]['T']!=S['T'] and S['T'] in (3274,3276,3278): print(k,S['T'],round(S['p'],4),[round(q,2) for q in S['eye']],[round(q,4) for q in S['v']],S['dr'],flush=True)
pickle.dump(R,open('q5_%d.p'%k,'wb')); e.close()
