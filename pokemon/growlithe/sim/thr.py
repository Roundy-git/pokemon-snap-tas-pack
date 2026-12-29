from dyn import *
def stand(m,lat,turn):
    """cart at place m of block 5 after quarter turns (1 right, 2 left)"""
    q=CO.start(); k=0
    while (q.blk<5 or q.m<m) and k<40000: q.cp=lat; q.rx=0; CO.step(q,0x10,0,0); k+=1
    for b in turn:
        CO.step(q,b,0,0)
        for _ in range(24): CO.step(q,0,0,0)
    q.zoom=0; return q
R_=pickle.load(open('dyn.p','rb')); seen=[]
for k,f,(D,M) in R_:
    if all(abs(f-g)>.01 for g in seen): seen.append(f)
    else: continue
    if len(seen)>3: break
    m0=E[D['i'],3]; lat=E[D['i'],4]; e=D['eye']; ev=D['ev']; print('\n',k,round(f),'eye',np.round(e),'ball',np.round(ev[-1][2:]),'mons',[(NAME[q[0]],round(q[2]),round(q[4]),round(q[5],2)) for q in M],'view yaw %.2f'%(D['yaw']%6.283))
    for j,(s,kd,x,z) in enumerate(ev):
        res=[]
        for mm in ((m0-.03,m0-.015) if kd else (m0-.24,m0-.18,m0-.12,m0-.07,m0-.03)):
            for tn in ((),(2,),(1,)):
                q=stand(mm,lat,tn); L=CO.landings(q,0xA2 if kd else 0xA3,contact=1 if kd else 0); ok=L[...,4]>0; d=np.hypot(L[...,0]-x,L[...,2]-z); d[~ok]=1e9; u=np.unravel_index(d.argmin(),d.shape)
                res.append((float(d[u]),round(mm,3),tn,u[0]-60,u[1]-90,int(L[u][3]),round(float(q.m),3)))
        res.sort(); print('  ','ball' if kd else 'apple',int(s),(round(x),round(z)),'closest throws (miss, road place, turn, crosshair, steps, m):',[(round(r[0],1),*r[1:]) for r in res[:3]])
