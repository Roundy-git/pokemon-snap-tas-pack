from jp import *
from jrd import rows
PK={};PJ={}
for n,T,e,p,lat,b,M in rows('/srv/jp/nok3.csv'):
    for m in M:
        if m['o'][-4:]=='1f78': PK[T]=(m['x'],m['y'],m['z'])
        if m['o'][-4:]=='b438': PJ[T]=(m['x'],m['y'],m['z'])
def pos(P,T):
    a=[t for t in (T,T-1,T+1,T-2,T+2) if t in P]; return P[a[0]] if a else P[min(P,key=lambda t:abs(t-T))]
g=JG('t3',112); dT=1; t0=time.time(); g.load('h3'); K3=0x1f78
KO=float(sys.argv[1]) if len(sys.argv)>1 else 45.; TK=lambda t:(*[a+b for a,b in zip(pos(PK,t+dT),(0,KO,0))],55.)
while g.z.m<.352: g.step('R')
print('T',g.T(),'p',g.z.m,g.z.eye[:],round(time.time()-t0)); g.save('k0'); best=None
for sd in range(5):
    if time.time()-t0>85: break
    g.load('k0'); stall(g,2775,first=['C_Left','C_Right'][sd%2])
    while g.z.turn: g.step()
    h=ridethrow(g,'A',TK,2838-dT,2875-dT,2846-dT,seed=sd,secs=5,fl=(20,85)); print(sd,'pred',h and h+dT,'T',g.T(),'p',round(g.z.m,3),round(time.time()-t0),flush=True)
    if h is None: continue
    w=watch(g,K3,'676c0',110); print('  hit',w,[m for m in g.jm() if m[1]==K3])
    if w: 
        if best is None or abs(w-2846)<best: best=abs(w-2846); g.save('k3')
        if w<2870: break
g.e.close()
