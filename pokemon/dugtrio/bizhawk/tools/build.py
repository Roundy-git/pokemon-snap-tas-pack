import sys,pickle; sys.path.insert(0,'/srv/bz'); import tr
L,ph=pickle.load(open('/srv/bz/full.p','rb')); print('shot part ends at',len(L))
for n in 'ABC': L+=pickle.load(open('/srv/bz/end%s.p'%n,'rb'))
for i in range(6): L+=[('A',0,0)]*2+[('',0,0)]*100
L+=[('',0,0)]*180
tr.make_bk2('/srv/bz/w/Dugtrio4910.bk2',L); print(len(L)); m=max(abs(q[1]) for q in L[2247:5400]); print('max stick',m)
