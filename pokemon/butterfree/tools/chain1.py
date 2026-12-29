from chain import *
t0=time.time(); s=T('chain'); e=s.e; e.load('/srv/bz/w/bf_dg.State'); e.step()
for i in range(26): e.step('',0,60)
for i in range(3): e.step()
S0='/srv/bz/w/bf_ch0.State'; e.save(S0); lead=70; u=-2800; st=S0; Y=[]
for k in range(4):
    if time.time()-t0>85: break
    print('throw',k+1); u,b,y=s.solve(st,lead,u)
    if u is None: print('not found'); break
    # keep: replay up to 47 inputs after the throw and save there
    s.trial(st,u,lead,watch=max(47,b[2]+30)); st='/srv/bz/w/bf_ch%d.State'%(k+1); e.save(st); print('  C y now',round(s.C()['p'][1]),'cart',cart(e)[0]); lead=10; u=0
e.close()
