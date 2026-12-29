from sg2 import *
import mg, numpy as np
def best(eye,M,want=(0,1)):
    B=(0,0,0)
    for y in np.arange(1.7,2.3,.03):
        for p in np.arange(-.04,.3,.03):
            v,s,o=mg.score(eye,y,p,M,want)
            if v>B[0]: B=(v,y,p)
    for d in (.01,.004):
        v0=B
        for i in range(-3,4):
            for j in range(-3,4):
                v,s,o=mg.score(eye,v0[1]+i*d,v0[2]+j*d,M,want)
                if v>B[0]: B=(v,v0[1]+i*d,v0[2]+j*d)
    return B
if __name__=='__main__':
    import numpy as np; mg.terrain(False)
    for t in ('h1_130','h2_130','h3_130'):
        D=pickle.load(open(W+'k2_%s.p'%t,'rb'))
        for n in range(148,161):
            eye,R,p,c=D[n]; hh=R[0][2]=='run'
            M=[('hit',.7,*R[0][0],R[0][1]),('hit',.7,R[1][0][0],R[1][0][1],R[1][0][2],R[1][1]),('pulse',R[2][3],*R[2][0],R[2][1])]
            B=best(eye,M); o=mg.score(eye,B[1],B[2],M)[2]; print(t,n,R[0][2],[round(float(q),3) for q in B],o[:,3].tolist(),R[2][0],round(R[2][3],1),flush=True)
