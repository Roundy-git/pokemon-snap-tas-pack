import sys; sys.argv=['x','1','1']
from jo import *
for n in ('Y0','Y1'):
    log,r=pickle.load(open(n+'.r','rb')); Q=replay(log); q=r[3][2]; f=struct.unpack('>8f',r[3][1][1][:32]); d=det(Q); print(n,'game',q['score'],q['clr'][:5],q['tot'][:5],f[2:],'sim',d.total,list(d.clr)[:4],list(d.tot)[:4],Q.z.eye[:],Q.z.at[:])
