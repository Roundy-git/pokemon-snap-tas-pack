from s1 import *
import random; random.seed(int(sys.argv[2])); t=sys.argv[1]; ph=[]
p=min((q for q in pickle.load(open(f'/tmp/w/b6_{t}.p','rb'))['photos']),key=lambda q:abs(getpk(q,0)[0]-113)); E=struct.unpack('>3f',p[8:20]); q=getpk(p,0)[1:4]
for s in range(250):
    at,_=aim_px(E,(q[0],q[1]+66,q[2]),random.gauss(30.5,2.5),random.gauss(18,2)); ph.append(setf(p,20,*at))
s=sorted(a['score'] for a in prun(ph,n=1)); print(t,round(E[0]),'med',s[125],'max',s[-1],*[(k,sum(x>=k for x in s)) for k in(4400,4450,4480,4490,4500,4510)])
