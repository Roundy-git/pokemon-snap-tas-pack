from s1 import *
import random; random.seed(int(sys.argv[1])); ph=[];m=[]
for x in range(-2130,-2060,5):
    E=eye_at(x)
    for t in range(0,50,2):
        for s in range(7):
            px,py=random.uniform(3.5,20),random.uniform(4,12); at,_=aim_px(E,M2C,px,py); ph.append(setpk(setf(hid,8,*E,*at),1,t=t+random.uniform(0,2))); m.append((x,t,px,py))
t0=time.time(); r=prun(ph,n=4); pickle.dump((m,[(a['clr'][1],a['tot'][1]) for a in r]),open('/tmp/w/vis%s.p'%sys.argv[1],'wb')); print(len(ph),time.time()-t0)
D={}
for k,a in zip(m,r): D.setdefault(k[:2],[]).append(bonus(a['clr'][1],a['tot'][1]) if a['tot'][1] else 0)
print('mean bonus; rows cart x, cols phase/2')
for x in sorted({k[0] for k in D}): print(x,' '.join('%3d'%(sum(D[x,t])/7) for t in range(0,50,2)))
print('P(>=100)')
for x in sorted({k[0] for k in D}): print(x,' '.join('%3d'%(100*sum(b>=100 for b in D[x,t])/7) for t in range(0,50,2)))
