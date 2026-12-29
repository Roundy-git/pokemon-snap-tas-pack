from nav import *
import json
e=Biz('path'); menu(e,4)
L=[]
while 1:
    e.step(); 
    if e.n%4: continue
    b=e.w(0x80366BAC)
    if not b: continue
    c=e.w(0x80382C30); d=e.w(b+4); cam=[e.rf(c+0x3c+4*i) for i in range(6)]
    L.append((e.n,e.w(0x80040CF4),e.w(b),e.rf(0x80366BA4),cam,[e.rf(d+4+4*i) for i in range(3)]))
    if len(L)%60==0: print(L[-1],flush=True)
    if e.w(b)>=2 and L[-1][3]>.3 or e.n>9000: break
json.dump(L,open('path.json','w')); e.close()
