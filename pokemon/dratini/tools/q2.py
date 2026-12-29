from ctl import *
k=int(sys.argv[1]); e=Biz('p%d'%k); f='/srv/bz/w/c1s.State'
for _ in range(10): e.step()
def pl(TT,TC,yt,pt,Yp,T2=3180):
    return dict(ev=[(3046,'A'),(TC,'C_Right'),(TT,'A')],yaw=lambda T: None if T<TC+24 else (yt if T<TT+4 else yt+(Yp-yt)*min(1,(T-TT-4)/90)),pit=lambda T: None if T<TC+24 else pt if T<TT+4 else 0.)
t0=time.time()
for TT,yt,pt in [(3140,.27,-.13),(3138,.27,-.11),(3140,.25,-.12),(3138,.25,-.13),(3140,.29,-.14),(3142,.27,-.14)][k::3]:
    P0=pl(TT,3056,yt,pt,-.28); e.load(f); e.step(); L=drive(e,P0['ev'],3278,P0['yaw'],P0['pit'],logfull=(3130,3280),cap=60)
    dr=[(S['T'],[d for d in S['dr'] if abs(d[2][0]+5568.9)>1],round(S['p'],4)) for S in L if 'dr' in S and any(abs(d[2][0]+5568.9)>1 for d in S['dr'])][:1]
    th=[S for S in L if S.get('p') and S['T']>=TT+2][0]
    print(k,(TT,yt,pt),'view',[round(q,3) for q in th['v']],round(th['p'],4),[round(q) for q in th['eye']],'dr',dr,'em',emerg(L),flush=True)
    S=L[-1]; print(k,'   end',S['T'],round(S['p'],4),round(S['lat'],3),[round(q,2) for q in S['eye']],[round(q,4) for q in S['v']],S['dr'],flush=True)
e.close()
