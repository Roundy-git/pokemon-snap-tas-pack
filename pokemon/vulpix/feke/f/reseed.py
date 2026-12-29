from rl2 import *
C.c_float.in_dll(AL,'QMIN').value=3.2; k=0
for wn in ('N1','N2'):
    w=ldw('w_%s.p'%wn); w.nrand=0
    for f in sorted(glob.glob('pool_c/%s*'%wn),reverse=True)[:70]:
        o=pickle.load(open(f,'rb')); k+=1; r=anneal(w,len(o[1]),[tuple(a) for a in o[1]],.8,k,60); B=judge(w,r,(0,))
        if B[0]: pickle.dump((B[0],r[1],B[1],r[0]),open('pool/%sF_%05d_0_%d.p'%(wn,B[0],k),'wb'))
