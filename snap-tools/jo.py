from s1 import *
import random; random.seed(3); E=struct.unpack('>3f',base[8:20]); q=getpk(base,0)[1:4]; ph=[];K=[]
for sd in(.25,1,2.5):
    for i in range(500):
        at,_=aim_px(E,(q[0],q[1]+66,q[2]),30.41+random.gauss(0,sd),17.56+random.gauss(0,sd)); ph.append(setf(base,20,*at)); K.append(sd)
r=prun(ph,n=4)
for sd in(.25,1,2.5):
    s=sorted(a['score'] for a,k in zip(r,K) if k==sd); print('jitter',sd,'med',s[250],'max',s[-1],[(k,sum(v>=k for v in s)) for k in(4400,4450,4470,4490,4500,4510)])
