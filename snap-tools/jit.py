from s1 import *
import random; random.seed(5); ph=[];m=[]
for t in 'abc':
    for p in pickle.load(open(f'/tmp/w/keep/b6_{t}.p','rb'))['photos']:
        E=struct.unpack('>3f',p[8:20]); 
        if not -2138<E[0]<-2080: continue
        q=getpk(p,0)[1:4]
        for k in range(40):
            at,_=aim_px(E,(q[0],q[1]+66,q[2]),random.gauss(31,2.5),random.gauss(18.5,2)); ph.append(setf(p,20,*at)); m.append((t,round(E[0]),round(getpk(p,1)[0]%50)))
r=prun(ph); D={}
for k,a in zip(m,r): D.setdefault(k,[]).append((a['score'],a['same'],a['tot'][0]))
for k,v in D.items(): s=sorted(x[0] for x in v); print(k,'med',s[20],'max',s[-1],'>=4400',sum(x>=4400 for x in s),'>=4450',sum(x>=4450 for x in s),'bonus max',max(x[1] for x in v))
