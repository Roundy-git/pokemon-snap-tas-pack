from rs import *
J=[dict(tag=f'x{w}_{k}',d=211,T=911,cpo=3,single=1,sa=15,seed=k,aim0=830,extra=[[w,w+25,(60<<16) if k==0 else (0xC4<<16)],[w+30,w+50,(0xC4<<16) if k==0 else (60<<16)]]) for w in (230,300,380,460,540,620,680,740,780) for k in (0,1)]
R=runs(J,'full.py'); 
for j,r in zip(J,R): print(j['tag'],[e[1] for e in r[1]])
