import sys; sys.argv=sys.argv[:1]; exec(open('rsc.py').read().split('T=[];P=[]')[0]); import glob,math
P=[];Q=[];bad={}
for f in glob.glob('/tmp/w/mu_*_*.p'):
    for r,s in pickle.load(open(f,'rb')):
        if not any(struct.unpack('>I',r[0x20+24*k:0x24+24*k])[0]==0x258a900 for k in range(12)): bad[f]=bad.get(f,0)+1; continue
        P.append(sw(r,k0(r))); Q.append((f[-6:-2],s))
o=prun(P); R=[]
for p,(f,s),x in zip(P,Q,o):
    q=struct.unpack('>6f',p[8:32]); R.append((x['score'],x['same'],f,round(getpk(p,0)[0],1),[round(v,1) for v in q[:3]],round(math.atan2(q[3]-q[0],q[5]-q[2]),4),round(math.asin((q[4]-q[1])/20),4),s['z'],s['mn'],s['ty'],s['tp']))
print(bad); R.sort(key=lambda r:-r[0]); print(len(R)); 
for r in R[:15]: print(r)
from collections import Counter; print(sorted(Counter(r[0] for r in R).items())[-12:])
pickle.dump((R,P,Q),open('/tmp/w/rmu.p','wb'))
