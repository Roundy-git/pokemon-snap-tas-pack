# back Meowth alone: odds of each bonus over random sub-pixel aim. args: seed n cxlo cxhi tlo thi
from s1 import *; import random,contextlib,io
a=sys.argv; random.seed(int(a[1])); n=int(a[2]); c0,c1,t0_,t1_=map(float,a[3:7]); ph=[];K=[]
with contextlib.redirect_stdout(io.StringIO()): from f import bonus
for _ in range(n):
    x=random.uniform(c0,c1); t=random.uniform(t0_,t1_)%50; px=random.uniform(8,20); py=random.uniform(3.5,9); E=eye_at(x); at,_=aim_px(E,M2C,px,py); ph.append(setpk(setf(hid,8,*E,*at),1,t=t)); K.append((x,t,px,py))
T=time.time(); r=prun(ph); O=[(*k,s['clr'][1],s['tot'][1],bonus(s['clr'][1],s['tot'][1]) if s['tot'][1] else 0) for k,s in zip(K,r)]; pickle.dump(O,open(f'/tmp/w/ph2_{a[1]}.p','wb')); print(len(O),time.time()-T)
