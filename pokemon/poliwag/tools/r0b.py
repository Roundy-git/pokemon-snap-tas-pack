from lib import *
e=open_('r0b'); e.load(W+'L2_24_11_60_25.State'); L=pickle.load(open('R1.p','rb')); i=0
while T(e)<1280: e.step(*L[i]); i+=1
e.save(W+'R0.State'); pickle.dump(L[:i],open('R0.p','wb')); print(i,T(e),cart(e)['p']); e.close()
