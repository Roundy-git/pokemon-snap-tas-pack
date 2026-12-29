from s1 import *; import random,glob
random.seed(4); O=sum((pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/foc_*.p')),[]); O=sorted(O,reverse=True)[:18]; ph=[];K=[]
for j,o in enumerate(O):
    _,x,t,px,py=o[5]
    for i in range(170):
        x1=x+random.gauss(0,1); E=eye_at(x1); at,_=aim_px(E,M2C,px+random.gauss(0,.12),py+random.gauss(0,.12)); q=setpk(setf(hid,8,*E,*at),1,t=max(0,t+random.gauss(0,.6)))
        for z in range(2,12): q=q[:0x20+24*z]+bytes(24)+q[0x38+24*z:]
        ph.append(q); K.append(j)
r=prun(ph); D={}
for k,a in zip(K,r): c,T=a['clr'][1],a['tot'][1]; D.setdefault(k,[]).append(bonus(c,T) if c>=4 and T else 0)
for k,v in D.items(): print(O[k][0],O[k][5][1:],'mean %.0f'%(sum(v)/len(v)),{q:'%.0f%%'%(100*sum(b>=q for b in v)/len(v)) for q in(80,90,100,110,120)})
