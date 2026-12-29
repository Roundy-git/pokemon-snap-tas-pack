import pickle,glob,math,itertools,struct
import numpy as np
from geo2 import cart,g
from oraclev import base,getpk
def layouts(mn=5700):
    out=[]
    for f in glob.glob('/tmp/w/climb_*.p'):
        for b in pickle.load(open(f,'rb')):
            if b[0]<mn: continue
            t,cp,D,yaw,pit,G=b[2]; c=cart(t,cp); P=[(d*math.sin(yaw+a),d*math.cos(yaw+a)) for a,d in G]; out.append((b[0],(c[0],c[2]),np.array(P),(D[0],D[1]+4000),yaw))
    out.sort(key=lambda o:-o[0]); keep=[]
    for o in out:
        if all(np.sqrt(((o[2]-k[2])**2).sum()/4)>18 for k in keep): keep.append(o)
    return keep
if __name__=='__main__':
    L=layouts(); print(len(L)); 
    for l in L[:25]: print(l[0],[round(x) for x in l[1]],[[round(l[1][0]+p[0]),round(l[1][1]+p[1])] for p in l[2]])
