from g import *
PL=[(-1030,-685),(-567,-2082),(-1103,-1348)]
q=co.start(); 
while q.blk<5: q.cp=.5; co.step(q,0x10,0,0)
for mm in np.arange(.02,.37,.03):
    while q.m<mm: co.step(q,0,0,0)
    o=[]
    for tn in (0,1,2):
        z=cpy(q)
        if tn:
            co.step(z,tn,0,0)
            for _ in range(20): co.step(z,0,0,0)
        L=co.landings(z,0xA2,contact=1); ok=L[...,4]>0
        for i,(x,zz) in enumerate(PL):
            d=np.hypot(L[...,0]-x,L[...,2]-zz); d[~ok]=1e9; d[abs(L[...,1]-312)>3]=1e9; n=int((d<130).sum())
            if n: u=np.unravel_index(d.argmin(),d.shape); o.append((i,tn,n,round(float(d.min())),(u[0]-60,u[1]-90)))
    print(round(mm,2),round(q.m,3),np.round(q.eye[:]),o)
