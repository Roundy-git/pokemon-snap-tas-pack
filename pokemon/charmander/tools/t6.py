from auto import *
P=Au('t1','/srv/bz/w/b4.State',secs=300); e=P.e; t0=time.time(); lim=float(sys.argv[1]); n=0; kicked=False; last=0
while time.time()-t0<lim:
    C=P.ch(); A=[P.dist(q['x'],q['z']) for q in C]
    if P.T()-last>60: P.show(); last=P.T(); print('   p%.3f egg %s dist'%(gpp(P),P.egg),sorted(int(a) for a in A),flush=True)
    if len(C)==6 and P.egg and gpp(P)>4.39 and (sorted(A)[-1]<1500 or P.T()>5400):
        E=P.pe[0]; P.turn(math.atan2(-6525-E[0],1184-E[2]),.15); 
        while P.T()-P.lt<47: P.step()
        P.step('A'); P.lt=P.T(); print('KICK',P.T(),flush=True); e.save('/srv/bz/w/kick.State'); pickle.dump(P.inp,open('kick.p','wb')); P.wait(50); continue
    g,a,C_=P.choose()
    if g<60 or P.T()-getattr(P,'lt',-99)<20: P.wait(8); continue
    P.go(a); P.wait(25)
    if gpp(P)>4.8: break
P.show(); e.save('/srv/bz/w/end6.State'); pickle.dump(P.inp,open('end6.p','wb')); e.shot('/srv/bz/w/t6.png'); print(gpp(P),time.time()-t0); e.close()
