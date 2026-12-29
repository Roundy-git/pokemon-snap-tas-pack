from rl2 import *
C.c_float.in_dll(AL,'QMIN').value=3.2; w=ldw('w_N2.p'); w.nrand=0
f=sorted(glob.glob('pool/N2F*'))[-1]; o=pickle.load(open(f,'rb')); a=[tuple(q) for q in o[1]]
for cb in (0,1):
    on(bool(cb)); r=anneal(w,7,a,5,3,60); on(False); print(cb,r[0],'ev/s',r[3]/5, 'real calls/s',C.c_int.in_dll(AL,'NREAL').value/5)
w2=cpw(w); m=len(a)-2
for q_ in a[:m]: AL.doact(co.c,C.byref(w2),C.byref(Act(*q_)))
on(True); r=anneal(w2,2,a[m:],5,3,60); print('tail2 ev/s',r[3]/5,r[0])
