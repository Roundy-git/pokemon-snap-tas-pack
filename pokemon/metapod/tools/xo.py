import sys; sys.argv=['x','1','1']
from jp import *; import glob, ctypes as CT
import ph
D=[]
for f in glob.glob('jp_*.p')+glob.glob('gs_*.p'):
    for w in pickle.load(open(f,'rb')): 
        l=w[1][6]; D.append((l,w[2],w[3]))
rng.shuffle(D); D=D[:120]; X=[]
for l,c,t in D:
    Q=replay(l); X.append((pscene_args:=(Q.z.eye[:],Q.z.at[:],pose_of(Q.m)),c,t))
L=ph.L; L.setopt.argtypes=[CT.c_int,CT.c_double,CT.c_double]; L.setcr.argtypes=[CT.c_double]*2
def test(r,xo,yo,cr=1,pn=5):
    L.setopt(r,xo,yo); L.setcr(cr,pn); ok=0; er=[0]*4; ec=[0]*4
    for (e,a,q),c,t in X:
        s_,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a_,t_) for a_,t_,y in q))
        for k in range(4): move(s_,m,k,(PM[k][0],q[k][2],PM[k][1]),PM[k][2])
        s_['_a'][0][...]=s_['mats']; d=fast(s_,np.array(e,np.float32),np.array(a,np.float32),m)
        for k in range(4): er[k]+=abs(d.tot[k]-t[k])>4; ec[k]+=abs(d.clr[k]-c[k])>4
    return ec,er
print(len(X)); print('base',test(0,0,0))
for r in (0,1,2):
    for xo in (-.5,-.25,-.125,0,.125,.25,.5):
        for yo in (0,): print(r,xo,yo,test(r,xo,yo),flush=True)
