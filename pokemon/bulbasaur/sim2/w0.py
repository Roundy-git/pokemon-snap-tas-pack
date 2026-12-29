from vs import *
for k in (1599,1799,1999,2199,2399):
    g=fake(k); w=world(g); w.nrand=0; open('st/w_m%d.wb'%(k+1),'wb').write(bytes(w)); print(k,dsc(w),g.z.thr)
