import sys,os,subprocess
# worker: g1 g2 secs T0...
g1,g2,secs=sys.argv[1:4]; sys.argv=['j3.py',secs,g1,g2,sys.argv[4]]+sys.argv[4:]
Ts=[int(x) for x in sys.argv[5:]]
import j3
for t in Ts:
    j3.T0=float(t); R=[r for r in j3.f(t)]; 
    for v,a,c in R[:1]: x=j3.ev(c,a); print(g1,g2,'T0',t,round(v),x[1],'main',a,'aLOW',c[0],'z',round(c[1]),'ph',int(x[2][7]),'off',round(x[2][4]),'thr',c[3:6].round(2).tolist(),'dips',x[3].round().tolist(),flush=True)
