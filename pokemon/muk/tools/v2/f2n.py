import pickle,math,numpy as np
_B={}
for k in range(3): _B.update(pickle.load(open('/tmp/m/f2b_%d.p'%k,'rb')))
_X=sorted({k[0] for k in _B});_Z=sorted({k[1] for k in _B});_Y=sorted({k[2] for k in _B})
_A=np.array([[[(_B[(x,z,y,4)]+_B[(x,z,y,18)])/2 for y in _Y] for x in _X] for z in _Z],'f8')-4500
def F2N(x,z,y=1.6):
    fx=np.interp(x,_X,range(len(_X))); fz=np.interp(z,_Z,range(len(_Z))); a=min(int(fx),len(_X)-2); b=min(int(fz),len(_Z)-2); u,v=fx-a,fz-b; o=max(0,_X[0]-25-x,x-_X[-1])+max(0,_Z[0]-20-z,z-_Z[-1]-20); t=(y%(2*math.pi))/(math.pi/6); c=int(t)%12; w=t-int(t)
    S=(1-w)*_A[:,:,c]+w*_A[:,:,(c+1)%12]
    return (1-u)*(1-v)*S[b,a]+u*(1-v)*S[b,a+1]+(1-u)*v*S[b+1,a]+u*v*S[b+1,a+1]-o*.35
