from B import *
import pickle,time
from sq9 import seqof
w=int(sys.argv[1]); PL=[(P,rs) for P in(41,42,43,44,45,46,47,48,49,50) for rs in range(86,97) if 131<=P+rs<=141 and (P,rs) not in((42,90),(43,89),(47,86),(42,92),(50,90),(43,94),(50,91),(42,91),(43,91),(45,88),(44,90),(46,87))]
import random; random.Random(3).shuffle(PL); PL=PL[w::4]; e=Biz('t32_%d'%w,secs=100); e.step(); R={}; t0=time.time()
for P,rs in PL:
    if time.time()-t0>70: break
    e.load('/srv/bz/w/M8000.State'); q=seqof(P,rs); base=68+P; ex={}; pr=None
    for i in range(base+560):
        e.step(*(q[i] if i<base else ('R' if i-base>=rs else '',0,0)))
        if i-base>235:
            c=cart(e); s={k[1]:v for k,v in stars(e).items() if k[0]==121}
            for k in(1,2,3):
                if k in s and s[k]['fl']==0 and k not in ex: ex[k]=(i-base,c['T'],pr,s[k]['yaw'])
            pr=c['seed']
            if len(ex)==3: break
            if 1 in ex and i-base>ex[1][0]+135: break
    R[P,rs]=ex; pickle.dump(R,open('t32_%d.p'%w,'wb'))
e.close(); print(w,len(R),'of',len(PL))
