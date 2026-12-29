from pg import *
O={0x8020a9e8:0,0x8020c838:1,0x8020e6b8:2}; trg=[851,751,597]; R=[{},{},{}]
e=Biz('rd4',secs=50); e.load('/srv/bz/w/D1_1440.State')
for n in range(1441,1700):
    e.step('',0,0); e.c={}
    for p in pokes(e,(16,)):
        k=O.get(p['obj'])
        if k is None: continue
        ud=e.w(p['obj']+0x58); R[k][n-trg[k]]=[e.rf(ud+0x100+4*i)-p['P'][i] for i in range(3)]
e.close(); import numpy as np
for k in range(3):
    A=np.tile([0.,37,0],(1200,1)); 
    for i,v in R[k].items(): A[i]=v
    A.astype('f8').tofile('/tmp/w/off_%s.bin'%'ace'[k]); print('ace'[k],min(R[k]),max(R[k]),A[min(R[k])],A[max(R[k])])
