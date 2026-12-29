import pickle
from ds import *
import sys
SQ,ZS=pickle.load(open('seq_%s.p'%sys.argv[1],'rb')); ZS=[wb(z) for z in ZS]; tt={}
def seq(i,src):
    out=[];p=None
    return out
for i in range(3):
    print('mon',i); p=q=None; last={}
    G_=[]
    for t,e,r in SQ:
        if G_ and G_[-1][0]==t: G_[-1]=(t,)+r[i]
        else: G_.append((t,)+r[i])
    for a,b in zip(G_,G_[1:]):
        if a[1]!=b[1] or b[2]<a[2]: print('  game',a[0],a[1:],b[0],b[1:])
    Zs=[(z.c.t,sorted(z.v,key=lambda v:v.seq)[i]) for z in ZS]
    for (t,a),(u,b) in zip(Zs,Zs[1:]):
        if a.an!=b.an or b.at<a.at: print('  sim ',t,(a.an,round(a.at,2),round(a.x,1),round(a.z,1)),u,(b.an,round(b.at,2),round(b.x,1),round(b.z,1)))
