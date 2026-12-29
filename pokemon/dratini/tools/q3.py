from ctl import *
k=int(sys.argv[1]); e=Biz('p%d'%k); f='/srv/bz/w/c_%s.State'%sys.argv[3]; TR=int(sys.argv[4])
for _ in range(10): e.step()
exec(open('q2.py').read().split('def pl')[1].join(['def pl','']).split('t0=')[0])
VAR=eval(sys.argv[2]); TE=int(sys.argv[5]) if len(sys.argv)>5 else 3222
for TT,yt,pt in VAR[k::3]:
    P0=pl(TT,TR,yt,pt,-.28); e.load(f); e.step(); L=drive(e,P0['ev'],TE,P0['yaw'],P0['pit'],logfull=(TT,3200),cap=60)
    ch=[(b['T'],hex(b['s']),[rolls(a['s'],3)[0][i]*n>>16 for i,n in((0,100),(1,100),(2,360))]) for a,b in zip(L,L[1:]) if a['s']!=b['s'] and b['T']>TT][:4]
    dr=[(S['T'],[(d[1],d[2],d[3]) for d in S['dr'] if abs(d[2][0]+5568.9)>1],[round(q) for q in S['eye']],round(S['p'],4)) for S in L if 'dr' in S and any(abs(d[2][0]+5568.9)>1 for d in S['dr'])][:1]
    v=[S for S in L if S.get('p') and S['T']>=TT+2][0]['v']; q=[S for S in L if S.get('p') and S['T']>=3162][0]
    if TE>3222: S=full(e); print(k,'   end',S['T'],round(S['p'],4),round(S['lat'],3),[round(q,2) for q in S['eye']],[round(q,4) for q in S['v']],S['dr'])
    print(k,(TT,yt,pt),'v',[round(z,3) for z in v],'eye@62',[round(z) for z in q['eye']],'\n  dr',dr,'em',emerg(L),flush=True)
e.close()
