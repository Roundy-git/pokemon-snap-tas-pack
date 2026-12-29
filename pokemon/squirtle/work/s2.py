# s2.py seed : from c0: ball at G3 from the jump at .27081, then ball at G2 from the jump at .29315 (or later)
from ride import *
w=ldb(open('st/c0.wb','rb').read()); sd=int(sys.argv[1]); sp=[(.29315,40),(.28213,20),(.27666,12)][int(sys.argv[2])]
for q in range(12): 
    pass
yb(.9,-1); cm(.2628,.2652); t=time.time(); L,i=snapb(w,2,.27081,70,secs=12,seed=sd,cset=2); print(sd,len(L),i[:6],round(time.time()-t,1))
if L:
    n=[u[0]&0x4000!=0 for u in L].index(True); print('  ball at step',n,'m',i[3])
    if n>=18:
        yb(.4); cm(0,0); seq(w,L); t=time.time(); L2,i=snapb(w,1,sp[0],sp[1],secs=15,seed=sd,cset=15); print(sd,sp,len(L2),i[:6],round(time.time()-t,1)); seq(w,L2); print(show(w)); 
        for k in range(200): 
            s=[v.st for v in w.v[1:]]; run(w,1)
            if [v.st for v in w.v[1:]]!=s: print('  ',k,show(w)[:16],[SN[v.st] for v in w.v])
        pickle.dump((L,L2),open('s2_%d.p'%sd,'wb'))
