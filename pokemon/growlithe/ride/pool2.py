from pool import *
q=co.start(); 
while q.blk<5 or q.m<.26: q.cp=.5; co.step(q,0x10,0,0)
for tn in(0,1,2):
    z=cpy(q); co.step(z,0,0,0)
    if tn:
        co.step(z,tn,0,0)
        for _ in range(20): co.step(z,0,0,0)
    L=co.landings(z,0xA2,contact=1); X=L[...,:3].reshape(-1,3); print(tn,np.round(np.array(z.at[:])-np.array(z.eye[:]),1),'x',X[:,0].min(),X[:,0].max(),'z',X[:,2].min(),X[:,2].max(),'y',np.percentile(X[:,1],[0,50,100]),'ok',L[...,4].sum())
    for x,zz in PL: d=np.hypot(X[:,0]-x,X[:,2]-zz); u=d.argmin(); print('  ',round(float(d.min())),X[u],np.unravel_index(u,(121,111)))
