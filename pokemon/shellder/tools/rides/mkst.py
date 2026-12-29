from r1 import *
# start states with another sideways position: small turn, then straight again; saved at step 165 after K
w=int(sys.argv[1]); g=G1('mk%d'%w,110); L=[(.42,.3),(.46,.2),(.5,0),(.54,-.2),(.58,-.3),(.64,-.4)]
for j,(l0,r) in enumerate(L):
    if j%3!=w: continue
    g.e.load('/srv/st/%s.State'%KS); g.e.c={}; g.inp=[]; g.par=KS; g.ev={}; T0=g.T; px=0
    while g.T-T0<165:
        g.watch(); q,l=g.q(); E,y,p=view(g.e); d=fol.cyaw(q); left=abs(l-l0); n=g.T-T0
        go=r and left>abs(math.sin(r))*.005*14 and not hasattr(g,'back%d'%j)
        if r and not go: setattr(g,'back%d'%j,1)
        ty=d+(r if go else 0); x,_=drive(px,0,wr(ty-y),0,cap=40,k=300,ac=4) if r else (0,0); px=x; g.step('R',x,0)
    q,l=g.q(); E,y,p=view(g.e); nm='%sL%d'%(KS,round(l0*100)); g.save(nm); print(nm,'q %.4f l %.4f rel %.3f'%(q,l,wr(y-fol.cyaw(q))),g.T,sum(1 for a in g.inp if a[1]),g.ev,flush=True)
g.e.close()
