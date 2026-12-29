from r1 import *
# save at k3=80, then throw at several times/types
w=int(sys.argv[1]); g=G1('th%d'%w,110)
if w==0:
    lg,o=ride(g,201,.8,35,60,'H',sv=(75,95),kend=60,secs=50); print(g.ev,lg[-1][:5],flush=True)
    for nm,btn,fr in (('H_75','A',0),('H_75','B',0),('H_95','A',0)):
        g.load(nm); g.ev=dict(pickle.load(open('st/%s.p'%nm,'rb'))[2]); L=[]; px=py=0
        for i in range(90):
            its=items(g.e); E,y,p=view(g.e); ms={k:(round(m['x']),round(m['y']),round(m['z']),round(m['yaw'],2)) for k in (1,2,3) for m in [mon(g,k)] if m}; L.append((g.T,g.q(),E,y,p,[(x['id'],x['st'],[round(z,1) for z in x['p']],[round(z,3) for z in x['v']]) for x in its],ms))
            g.step('R '+btn if i==2 else 'R')
        pickle.dump(L,open('th_%s_%s.p'%(nm,btn),'wb')); T0=L[0][0]
        for a in L[::3]:
            if a[5]: print(nm,btn,a[0]-T0,'E',[round(z) for z in a[2]],'y %.3f p %.3f'%a[3:5],a[5][:2],flush=True)
g.e.close()
