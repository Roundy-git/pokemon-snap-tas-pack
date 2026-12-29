from s1 import *
import random; random.seed(int(sys.argv[1])); R=pickle.load(open('/tmp/w/scored_m1.p','rb')); C=[]
for r in R:
    for p,q,s in zip(r['ph'],r['sc'],r['shots']):
        if -2117<s[2]<-2107 and 33<=s[1]<=40 and q[0]>=4380: C.append(p)
print(len(C)); ph=[];K=[]
def m1i(p): return next(i for i in range(12) if struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19==52 and getpk(p,i)[1]<-1700)
for i in range(2400):
    p=random.choice(C); E=struct.unpack('>3f',p[8:20]); q=getpk(p,m1i(p))[1:4]; mx=random.choice([28,31,34,37,40,43]); my=random.choice([15.5,18.5]) 
    at,_=aim_px(E,(q[0],q[1]+66,q[2]),mx+random.gauss(0,1),my+random.gauss(0,1)); ph.append(setf(p,20,*at)); K.append((mx,my))
r=prun(ph,n=4); D={}
for k,a in zip(K,r):
    o=sorted([i for i in range(12) if a['tot'][i]],key=lambda i:-a['tot'][i])[:2]; D.setdefault(k,[]).append((a['score'],a['same'],a['tot'][o[0]]-a['clr'][o[0]],a['tot'][o[1]] if len(o)>1 else 0))
for k,v in sorted(D.items()): s=sorted(x[0] for x in v); print(k,len(v),'med',s[len(s)//2],'bonus %.0f tot %.1f'%(sum(x[1] for x in v)/len(v),sum(x[3] for x in v)/len(v)),['%d:%.1f%%'%(t,100*sum(x>=t for x in s)/len(s)) for t in(4400,4450,4470,4490,4500)])
