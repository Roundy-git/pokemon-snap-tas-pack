from ctl import *
import hashlib
e=Biz('dt'); e.step(); S='/srv/bz/w/n1100.State'
def sig(): return (e.w(0x80040CF4),e.w(SEED),round(e.rf(0x80366BA4),7))
e.load(S); print(sig())
for i in range(20): e.step()
e.save('/srv/bz/w/dt.State'); print('saved',sig()); X=[('C_Left',0,0)]*2+[('',0,0)]*30
A=[]
for x in X: e.step(*x); A.append(sig())
e.load('/srv/bz/w/dt.State'); print('loaded',sig()); B=[]
for x in X: e.step(*x); B.append(sig())
print(A==B); 
e.load('/srv/bz/w/dt.State'); e.step(); C=[]
for x in X: e.step(*x); C.append(sig())
print('with blank',[a for a in A[:5]],B[:5],C[:5]); e.close()
