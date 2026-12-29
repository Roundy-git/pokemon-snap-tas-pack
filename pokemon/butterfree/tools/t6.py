from solve import *
r=Thr('q0',100); s0=2230
for dy,x2 in ((-.26,0),(-.29,0),(-.32,0),(0,0),(.05,0)):
    r.load('/srv/bz/w/U1.State'); aim(r,dy,.2,20)
    while r.steps()-s0<216: r.step()
    old=set(r.items()); y,p,E=r.view(); print('\ndy',dy,'view %.3f %.3f'%(y,p),'eye',[round(v) for v in E]); r.step('B')
    for i in range(16):
        it=[(k,v) for k,v in r.items().items() if k not in old]; yy,pp,_=r.view()
        for k,(q,v,_) in it:
            if i%2==0: print(' i%d st%d pos'%(i,r.steps()-s0),np.round(q).tolist(),'v',np.round(v,1).tolist(),'az %.3f el %.3f |v| %.0f view %.3f'%(math.atan2(v[0],v[2]),math.atan2(v[1],math.hypot(v[0],v[2])),np.linalg.norm(v),yy))
        r.step()
    a=r.abc()['C']['p']; print(' C az from eye %.3f'%math.atan2(a[0]-E[0],a[2]-E[2]),[round(v) for v in a],flush=True)
r.e.close()
