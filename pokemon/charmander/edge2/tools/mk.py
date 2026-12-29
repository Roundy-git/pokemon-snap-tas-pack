from geo import *
from lib import *
def tris(p,off=(0,0,0)):
    m=p['mats'].reshape(-1,4,4)/65536.; v=p['verts']; h=np.c_[v[:,1:4],np.ones(len(v))]; w=np.einsum('ij,ijk->ik',h,m[v[:,0].astype(int)])[:,:3]+np.array(off); return w[p['tris'][:,:3]].astype('f4'),np.array([i['gm'] for i in p['info']])[p['tris'][:,3]]
D={}
AN={0:(60,2),1:(80,2),3:(32,1),4:(30,2),8:(100,1),9:(55,2)}
L=[(a,float(t)) for a,(n,s) in AN.items() for t in range(0,n,s)]
for k,p in zip(L,poses([(4,a,t) for a,t in L],2)): D[k]=tris(p)[0]
T,g=tris(terrain(2,4,(-660,290,-480))); D['terrain']=(T,g,None); pickle.dump(D,open('/tmp/r/mk4_0.p','wb')); print(len(D),T.shape,T.min((0,1)),T.max((0,1)),np.unique(g&0x600),D[(8,38.)].min((0,1)),D[(8,38.)].max((0,1)))
