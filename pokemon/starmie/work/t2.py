from B import *
import pickle,numpy as np
P=pickle.load(open('path32.p','rb'))
e=Biz('t2',secs=115); e.step(); e.save('/srv/bz/w/dummy.State')
def run(plan,mx):
    e.load('/srv/bz/w/M8400.State'); n=0; i=0; a={}
    while n<mx:
        e.step(plan(n)); n+=1
        s=stars(e)
        for k in(2,3):
            q=s.get((121,k)); r=s.get((121,1))
            if q and r and k not in a and e.w(0x80040CF4) and q['fl']==0: 
                d=np.linalg.norm(P[1]-np.array(r['p']),axis=1); 
                if d.min()<2: a[k]=(int(d.argmin()),n)
        if len(a)==2: break
    return a
print('none',run(lambda n:'',150),flush=True)
for f in(20,60,69,70,71,72,73,74,75,83,84,85,86,87): print('one pause',f,run(lambda n:'Start' if n in(f,f+36) else '',220),flush=True)
print('many',run(lambda n:'Start' if n%36==5 else '',900),flush=True)
print('many B',run(lambda n:'Start' if n%80==5 else 'B' if n%80==41 else '',900),flush=True)
e.close()
