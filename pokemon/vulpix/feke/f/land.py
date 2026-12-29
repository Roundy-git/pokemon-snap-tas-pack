# how far can throws reach: landing spread along the road
import sys; sys.path.insert(0,'/srv/sim/s')
from cart import *; import numpy as np,math
W=[(0,0),(2000,1500),(1000,3500),(-2500,2000),(-7000,1000),(-10000,3000)]
co=course('volcano'); q=co.start(); n=0; k=0
while q.blk<4 and n<9000:
    co.step(q,0x10 if q.blk<1 else 0,0,0); n+=1
    if (q.blk==1 and n%300==0) or (q.blk>=2 and n%120==0):
        for di in range(4):
            z=cpy(q)
            for _ in range(di):
                co.step(z,1,0,0); 
                for _ in range(22): co.step(z,0,0,0)
            if z.blk!=q.blk: continue
            T=co.landings(z); w=W[z.blk]; ok=T[...,4]>0; P=T[ok]; 
            if len(P)==0: print('none'); continue
            X=P[:,0]+w[0]; Z=P[:,2]+w[1]; ex=z.eye[0]+w[0]; ez=z.eye[2]+w[1]; d=np.hypot(X-ex,Z-ez); a=np.degrees(np.arctan2(X-ex,Z-ez)); i=d.argmax(); print(n,z.blk,round(z.m,3),'eye',round(ex),round(z.eye[1]),round(ez),'dir',di,'n',len(P),'maxd',round(d.max()),'at',round(X[i]),round(P[i,1]),round(Z[i]),'steps',P[i,3],'med',round(np.median(d)))
