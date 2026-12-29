import sys
secs=sys.argv[1]; J=[x.split(',') for x in sys.argv[2:]]; sys.argv=['j4.py',secs,'9','60','1']
import j4,pickle
for g1,g2,t in J:
    j4.G1,j4.G2,j4.T0=float(g1),float(g2),float(t); R=j4.f(int(t))
    for v,a,c in R[:1]: x=j4.ev(c,a); print(round(v),x[1],g1,g2,'T0',t,'main',a,'aLOW',c[0],'z',round(c[1]),'ph',int(x[2][7]),'off',round(x[2][4]),'thr',c[3:6].round(2).tolist(),'aim',c[6:8].round(2).tolist(),'dips',x[3].round().tolist(),flush=True)
    pickle.dump(R,open('e4_%s_%s_%s.p'%(g1,g2,t),'wb'))
