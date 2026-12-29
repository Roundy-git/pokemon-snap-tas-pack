from ann import *
from PIL import Image,ImageDraw
CELL=.0085; NC=80; V0=-.06; SS=3; REF=850.; NT=57
def one(a):
    an,k=a; t=min(TOP[an],k*STEP[an]); p=poses([(59,an,float(t))],'volcano')[0]; o=np.zeros((24,NC),np.uint64)
    for f in range(24):
        yaw=f*math.pi/12; m=place(p,(0.,0.,REF),yaw).reshape(-1,4,4)/65536.; v=p['verts']; h=np.c_[v[:,1:4],np.ones(len(v))]; q=np.einsum('ij,ijk->ik',h,m[v[:,0].astype(int)])
        u=q[:,0]/q[:,2]; w=(q[:,1]-100)/q[:,2]+100/REF; X=(u/CELL+NC/2)*SS; Y=((w-V0)/CELL)*SS
        im=Image.new('L',(NC*SS,64*SS)); d=ImageDraw.Draw(im)
        for i,j,l in p['tris'][:,:3]: d.polygon([(X[i],Y[i]),(X[j],Y[j]),(X[l],Y[l])],fill=1)
        A=np.asarray(im).reshape(64,SS,NC,SS).sum((1,3))>=SS*SS*.35; o[f]=(A.astype(np.uint64)<<np.arange(64,dtype=np.uint64)[:,None]).sum(0)
    return a,o
if __name__=='__main__':
    J=[(an,k) for an in range(8) for k in range(TOP[an]//STEP[an]+1)]; B=np.zeros((8,NT,24,NC),np.uint64)
    with Pool(4) as p:
        for (an,k),o in p.imap_unordered(one,J,4): B[an,k]=o
    B.tofile('/srv/ga/mask.bin'); print(len(J),(B[:7]&(np.uint64(1)<<np.uint64(63))).any(),(B[:7,:,:,0]|B[:7,:,:,-1]).any())
