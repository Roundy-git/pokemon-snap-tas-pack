from s1 import *; from hm import ground
import random; random.seed(1)
A=pickle.load(open('/tmp/w/optc_5.p','rb')); A.sort(reverse=True); SR=pickle.load(open('/tmp/w/scored_m1.p','rb')); ph=[];K=[]
seeds=[]
def m1i(p): return next(i for i in range(12) if struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19==52 and getpk(p,i)[1]<-1700)
real=[(getpk(p,m1i(p)),s[1]) for r in SR for p,q,s in zip(r['ph'],r['sc'],r['shots']) if 33<=s[1]<=40 and q[0]>=4400]
for fitv,g in A[:3]:
    x,t,px,py=g; E=eye_at(x); at,_=aim_px(E,(-1887,329,733),max(24,min(39,px)),max(13,min(22,py)))
    for i in range(500):
        q,b=random.choice(real); p=setpk(setpk(setf(base,8,*E,*at),1,t=t%50),0,q[1],q[2],q[3],q[4],t=q[0]); ph.append(p); K.append((round(x,1),fitv[1:],[round(v,2) for v in q]))
r=prun(ph,n=4); S=sorted(((a['score'],a['same'],a['clr'][:2],a['tot'][:2],k,i) for i,(a,k) in enumerate(zip(r,K))),reverse=True)
for s in S[:8]: print(s)
import collections
for k in A[:3]: print(k, collections.Counter(s[0] for s in S if s[4][0]==round(k[1][0],1)).most_common(8))
pickle.dump([(s[0],ph[s[5]]) for s in S[:20]],open('/tmp/w/top4520.p','wb'))
