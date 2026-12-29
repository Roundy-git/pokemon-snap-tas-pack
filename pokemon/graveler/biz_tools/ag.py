import sys; F=sys.argv[1]; sys.argv=sys.argv[:1]; exec(open('/tmp/w/emu/rsc.py').read().split('T=[];P=[]')[0]); import math,numpy as np
r=open(F,'rb').read()[:0x3a0]; b=sw(r,k0(r)); E=struct.unpack('>3f',b[8:20]); J=[];ph=[]
for Y in np.arange(-3.0785,-3.0635,.0006):
    for q in np.arange(.246,.2821,.0015):
        J.append((round(float(Y),4),round(float(q),4))); ph.append(setf(b,8,*E,E[0]+20*math.cos(q)*math.sin(Y),E[1]+20*math.sin(q),E[2]+20*math.cos(q)*math.cos(Y)))
o=prun(ph); R=sorted([(x['score'],)+j for j,x in zip(J,o)],reverse=True); from collections import Counter
print(len(R),sorted(Counter(r[0] for r in R).items())[-6:]); print([r[1:] for r in R if r[0]==5980 or r[0]>5980])
if R[0][0]>5980: print(R[:4])
pickle.dump(R,open(F+'.ag','wb'))
