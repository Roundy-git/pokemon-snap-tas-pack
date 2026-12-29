from sr import *
w=ldw('w_M1.p'); w.nrand=0; O=pickle.load(open('fin_M1_3.p','rb')); z=cpw(w)
for a in O[0][1][:2]: AL.doact(co.c,C.byref(z),C.byref(Act(*a)))
for s in range(3): r=anneal(z,3,None,5,s,300); print(round(r[0]),r[3]/5)
