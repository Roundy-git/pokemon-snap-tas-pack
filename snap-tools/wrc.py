from s1 import *; from hm import ground
import random; random.seed(int(sys.argv[1])); ph=[];K=[]
CF={'WR':(-2118,(-1883,737),5.05,40.7,34.6,16.0),'mine':(-2112,(-1884,730),4.7,37,31.5,17.5)}
for i in range(2300):
    n=random.choice(list(CF)); x,(X,Z),Y,b,mx,my=CF[n]; E=eye_at(x+random.gauss(0,4)); X+=random.gauss(0,3); Z+=random.gauss(0,3); g=ground(X,Z)[0]
    at,_=aim_px(E,(X,g+66,Z),mx+random.gauss(0,1.5),my+random.gauss(0,1.2)); t=random.uniform(0,50)
    ph.append(setpk(setpk(setf(base,8,*E,*at),0,X,g,Z,Y,t=b+random.gauss(0,2)),1,t=t)); K.append((n,'idle 1-8' if 1<t<8 else 'idle other'))
r=prun(ph,n=4); D={}
for k,a in zip(K,r):
    for q in(k,(k[0],'all')): D.setdefault(q,[]).append((a['score'],a['same']))
for k,v in sorted(D.items()): s=[x[0] for x in v]; print(k,len(v),'med',sorted(s)[len(s)//2],'bonus %.0f'%(sum(x[1] for x in v)/len(v)),{t:'%.1f%%'%(100*sum(x>=t for x in s)/len(s)) for t in(4400,4450,4470,4490,4500)})
