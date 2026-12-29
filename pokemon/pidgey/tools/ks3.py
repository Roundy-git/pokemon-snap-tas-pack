from ks import *; import sys
s=int(sys.argv[1]); B=[]
import time; t0=time.time(); k=0
while time.time()-t0<50:
    tgt=random.Random(s*100+k).choice([(629,731,882,-1001),(629,729,882,-1006),(628,730,882,-1004)]); K=(9,10,11,12)[k%4]; b=opt(K,tgt,s*1000+k,5000); k+=1
    if min(p[0] for p in b[1])>=597: B.append((round(b[0],1),K,tgt,sorted(b[1]),[round(x,1) for x in ev(sorted(b[1]),tgt,True)[1:]]))
B.sort(key=lambda b:b[0]); print(k)
for b in B[:4]: print(b)
