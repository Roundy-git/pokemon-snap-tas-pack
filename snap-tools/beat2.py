from s1 import *
import random, numpy as np; from PIL import Image
random.seed(7); P=pickle.load(open('/tmp/w/keep/b6_b.p','rb'))['photos']
p=min(P,key=lambda p:abs(struct.unpack('>f',p[8:12])[0]+2112)); E=struct.unpack('>3f',p[8:20]); q=getpk(p,0)[1:4]
if sys.argv[1]=='s':
    ph=[];m=[]
    for t in range(0,150,3):
        for s in range(12):
            at,_=aim_px(E,(q[0],q[1]+66,q[2]),random.gauss(31,2),random.gauss(18.5,1.5)); ph.append(setpk(setf(p,20,*at),0,t=float(t))); m.append(t)
    D={}
    for k,a in zip(m,prun(ph,n=2)): D.setdefault(k,[]).append(a['score'])
    print(' '.join(f"{k}:{sorted(v)[6]}/{sum(x>=4400 for x in v)}" for k,v in D.items()))
else:
    at,_=aim_px(E,(q[0],q[1]+66,q[2]),31,18.5); r=prun([setpk(setf(p,20,*at),0,t=float(t)) for t in (0,13,26,40,50,58,66,76,88,100,115,130)],True,n=2)
    row=[]
    for d,z in r:
        Z=np.frombuffer(z,'>u2').reshape(26,48,64); im=np.full((48,66,3),90,np.uint8); im[:,:64][Z[2]!=0xfffc]=(0,255,0); im[:,:64][Z[3]!=0xfffc]=(255,0,0); row.append(im)
    Image.fromarray(np.vstack([np.hstack(row[:6]),np.hstack(row[6:])])).resize((1584,384),0).save('/tmp/w/beats.png')
