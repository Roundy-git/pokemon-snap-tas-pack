from rs import *; import random,sys
cp,d0,T0,n,se=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); J=[]
for k in range(n):
    r=random.Random(f'{cp}{d0}{T0}{k}{se}'); t=T0+round(r.gauss(0,3)); J.append(dict(tag=f'w{cp}_{d0}_{T0}_{se}_{k}',d=d0+round(r.gauss(0,se)),T=t,cpo=cp,single=1,sa=20,wob=r.choice([0,.2,.4]),aim0=t-r.randint(50,110),seed=k))
s=[]
for j,r in zip(J,runs(J,'full.py')): s.append((j['d']-d0,''.join(e[1] for e in r[1] if e[1] in 'gAx') or '-' if r else '?'))
print(cp,d0,T0,'A',sum(x=='A' for _,x in s),'of',len(s),sorted(s))
