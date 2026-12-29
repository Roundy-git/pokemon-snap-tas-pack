from ft import *
c=C3('cal',{1:(930,-220,260),2:(800,1380,75),3:(-200,2900,50,-.3,.55)}); W=dict(t5_w2=('t5','z1_2',2),t9_w3=('t9','z1_3',3),t8_w4=('t8','z2_3',4))
for f,(tg,nm,nt) in W.items():
    P={k:v for k,v in pickle.load(open(tg+'.ph','rb')).items() if k[0]==nm and k[1]==nt}; S=pickle.load(open(f+'.p','rb')); c.load(S); h3=[e[0] for e in c.ev if e[1]==3 and e[2]==3][-1]; V=wview(c); T0=c.T(); print(f,'T',T0,'h3',h3,'p%.4f'%c.p(),'view',[round(v,3) for v in V[1:]],'left',h3+108-T0,'photos',[(k[3],k[4],info4(P[k])[0]) for k in P])
    for n in (h3+102-T0,h3+108-T0):
        for sx,sy in ((-1200,-500),(-2000,-800)):
            xs,ex=prof(sx,n,80,12); ys,ey=prof(sy,n,60,3); r=shot(c,S,xs,ys,n); i=info4(r[4]) if r[4] else None; print('  n',n,sx,sy,'T',r[0]-h3,'p%.4f'%r[1],i and (i[0],i[1],i[2]),'same frame as',[k[3] for k in P if i and info4(P[k])[0]==i[0]],flush=True)
c.e.close()
