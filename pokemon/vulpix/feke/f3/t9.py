from rl2 import *
w=ldw('w_N2.p'); w.nrand=0; o=pickle.load(open('hv_N2_1.p','rb'))[0]
for T in (60,120):
    on(); r=anneal(w,3,o[1],15,5,T); on(False); print('T',T,r[0],r[3],'real calls',TT,C.c_int.in_dll(AL,'NREAL').value); print(judge(w,r,(0,))[0:2])
