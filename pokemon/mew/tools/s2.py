import sys; sys.path.insert(0,'/root/w/t'); from lib import *
import time
e=B('s2',secs=280); e.step(); t=time.time(); e.load(O+'g_800f20d0.st'); 
for i in range(80): e.track('Z')
e.save(O+'cut.st'); n0=e.cnt(); bad=[]; tot=0
for s in range(None or 8,22):
    e.load(O+'cut.st')
    for k in range(0,75):
        b='Z'
        if k%2==0 and k<s or k>s+30 and k%2==0: b+=' A'
        if k in(s,s+32): b='Z Start'
        e.step(b)
    ph=[e.photo(j)[1] for j in range(n0,e.cnt())]; m=e.mew() if e.w(0x8034AB94) else None; tot+=1
    ok=[p for p in ph if p and any(q[0]==151 and q[1]>=4 for q in p)]
    nob=[p for p in ph if any(q[0]==151 for q in p) and not any(q[0]==1037 for q in p)]
    print('pause at',s,'photos',len(ph),'valid Mew',len(ok),'barrier gone',len(nob),nob[:1],m and (m['an'],m['gate']),flush=True)
print(int(time.time()-t)); e.close()
