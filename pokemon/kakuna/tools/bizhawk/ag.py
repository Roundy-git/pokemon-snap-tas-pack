import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *; import math,numpy as np
def aimed(b,Y,q):
    E=struct.unpack('>3f',b[8:20]); return setf(b,8,*E,E[0]+20*math.cos(q)*math.sin(Y),E[1]+20*math.sin(q),E[2]+20*math.cos(q)*math.cos(Y))
def grid(b,Ys,Ps): 
    J=[(float(y),float(p)) for y in Ys for p in Ps]; return J,prun([aimed(b,*j) for j in J])
if __name__=='__main__':
    O=pickle.load(open(sys.argv[1],'rb'))
    for o in O:
        if str(o[0]) not in sys.argv[3:]: continue
        J,r=grid(o[2][-1],np.arange(1.684,1.728,.004),np.arange(float(sys.argv[2]),float(sys.argv[2])+.16,.005)); R=sorted(((a['score'],a['same'],j,a['clr'][:4]) for j,a in zip(J,r)),reverse=True,key=lambda x:x[:2]); s=np.array([x[0] for x in R]); print(o[0],len(R),'>=4600',(s>=4600).sum(),'>=4620',(s>=4620).sum(),[(x[0],x[1],[round(v,4) for v in x[2]],x[3]) for x in R[:4]],flush=True)
