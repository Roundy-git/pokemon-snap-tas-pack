from s1 import *; from hm import ground
import random; random.seed(2); P=pickle.load(open('/tmp/w/evo.p','rb'))[:3]; ph=[];K=[]
def mk(k,sa,sx,st):
    x,t,px,py=k; x+=random.gauss(0,sx); E=eye_at(x); at,_=aim_px(E,M2C,px+random.gauss(0,sa),py+random.gauss(0,sa)); return setpk(setf(base,8,*E,*at),1,t=max(0,t+random.gauss(0,st)))
for j,p in enumerate(P):
    for i in range(420):
        X,Z=random.uniform(-1893,-1874),random.uniform(724,750); g=ground(X,Z)[0]; q=mk(p[3],0,0,0); K.append((j,'M1',round(X),round(Z))); E=eye_at(p[3][0])
        ph.append(setpk(q,0,X,g,Z,5.05,t=random.uniform(35,43)))
    for lv,(sa,sx,st) in(('tiny',(.03,.3,.2)),('small',(.1,1,.6))):
        for i in range(250):
            q=mk(p[3],sa,sx,st); ph.append(setpk(q,0,y=-3000.)); K.append((j,lv,0,0))
r=prun(ph)
for j in range(3):
    f=[(a['score'],a['same'],k[2:]) for k,a in zip(K,r) if k[:2]==(j,'M1')]; f.sort(reverse=True); print(P[j][3],'full 4520+:',sum(a[0]>=4520 for a in f),'of',len(f),f[:4])
    for lv in('tiny','small'):
        b=[bonus(a['clr'][1],a['tot'][1]) if a['tot'][1] and a['clr'][1]>3 else 0 for k,a in zip(K,r) if k[:2]==(j,lv)]; print('  ',lv,{q:'%.1f%%'%(100*sum(v>=q for v in b)/len(b)) for q in(90,100,110,120)})
