from G import *
# go.py TAG STATE T0 "[wait,x,z,...]" nthrow pre  : throws so that apple lands at the planned step, then logs and saves state right after landing
tag,st,T0=sys.argv[1],sys.argv[2],int(sys.argv[3]); u=eval(sys.argv[4]); n=int(sys.argv[5]); pre=int(sys.argv[6]) if len(sys.argv)>6 else 75
g=P(tag); e=g.e; g.load(st); LOG=[]; g.on=lambda s:LOG.append(full(s)) if s.T%4<2 else 0; t0=time.time(); TL=T0
for i in range(n):
    TL+=int(u[3*i]); x,z=u[3*i+1:3*i+3]
    while g.T<TL-pre-36:
        for b in('C_Left','C_Right'):
            g.step(b); ride(g,17)
    trk(g,T_land(g,x,z),land=TL,mx=300); n0=0
    while n0<90 and not any(it['id']==163 and it['st']==2 and math.hypot(it['p'][0]-x,it['p'][2]-z)<45 for it in items(e)): g.step(); n0+=1
    it=[[round(v,1) for v in it['p']] for it in items(e) if it['st']==2]; ride(g,4); LOG.append(full(g)); print('land T%d plan %d'%(g.T-4,TL),it,g.desc(),flush=True); g.save('%s%d'%(tag,i)); TL=g.T-4
pickle.dump(LOG,open('log_%s.p'%tag,'wb')); print(time.time()-t0); e.close()
