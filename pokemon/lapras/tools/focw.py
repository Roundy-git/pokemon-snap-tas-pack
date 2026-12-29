from ride import *
r=Ride('rf','/srv/bz/w/beach857.State'); e=r.e; got=[0,0]; F=[]
while r.ls()<5000:
    l=r.ls(); b='Z' if l>=1020 else ''; tgt=None
    w=0 if 1050<=l<1640 else 1 if 4236<=l<4800 else None
    if w is not None:
        L=r.scan(); p=L.get([0,2][w])
        if p:
            tgt=r.at(p); fo=r.foc(p); F.append((l,w,round(p['t']),bool(p['flags']),fo,round(math.degrees(tgt[0]))))
            if fo and not got[w] and p['t']>20:
                for _ in range(3): r.step('Z A')
                got[w]=1; continue
    r.step(b,tgt)
for w in(0,1):
    v=[f for f in F if f[1]==w and f[4]]; s=[]
    for f in v:
        if s and f[0]-s[-1][1]<=4: s[-1][1]=f[0]
        else: s.append([f[0],f[0]])
    print(w,s,v[:1],v[-1:])
e.close()
