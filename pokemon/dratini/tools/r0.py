from g import *
e=Biz('r0'); t0=time.time(); L=[]
menu(e); e.shot('/srv/bz/w/r0a.png'); e.save('/srv/bz/w/v0.State')
lb=None; R='R' if len(sys.argv)<2 else ''
while time.time()-t0<105 :
    e.step(R)
    if e.n%2==0:
        S=st(e)
        if S['eye'] is None: break
        L.append((e.n,S))
        if S['bi']!=lb: lb=S['bi']; print(e.n,S,flush=True); e.save('/srv/bz/w/vb%d.State'%lb)
        if e.n%300==0: print(e.n,round(S['p'],3),[round(x) for x in S['eye']],round(time.time()-t0),flush=True)
pickle.dump(L,open('/srv/me/r0.p','wb')); e.save('/srv/bz/w/vend.State'); e.shot('/srv/bz/w/r0b.png'); print(e.n,time.time()-t0)
e.close()
