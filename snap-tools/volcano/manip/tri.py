from rs import *; import random,sys
a0,a1,cp=map(int,sys.argv[1:4]); J=[]
for k in range(a0,a1):
    r=random.Random(f'tri{k}{cp}'); t=911+round(r.gauss(0,3)); J.append(dict(tag=f't{cp}_{k}',d=211+round(r.gauss(0,1)),T=t,cpo=cp,sa=20,wob=.2,aim0=t-r.randint(50,110),seed=k,end=1500))
runs(J,'full.py')
