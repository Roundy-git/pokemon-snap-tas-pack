# outlines of every pose from 24 directions, for the quick score. mask.bin: [anim 8][step 48][dir 24][80 columns] 64 bit rows
import sys,os; sys.path[:0]=['/srv/g']; os.chdir('/srv/g')
from ann import *; from PIL import Image,ImageDraw; from multiprocessing import Pool
CELL=.0085; NC=80; V0=-.06; SS=3
def one(a):
    an,k=a; t=min(TOP[an],k*STEP[an]); p=poses([(58,an,float(t))],'volcano')[0]; o=np.zeros((24,NC),np.uint64)
    for f in range(24):
        yaw=f*math.pi/12   # camera looks along +z, Pokemon 450 in front
        m=place(p,(0.,0.,450.),yaw).reshape(-1,4,4)/65536.; v=p['verts']; h=np.c_[v[:,1:4],np.ones(len(v))]; q=np.einsum('ij,ijk->ik',h,m[v[:,0].astype(int)])
        u=q[:,0]/q[:,2]; w=(q[:,1]-95)/q[:,2]+95/450.; X=(u/CELL+NC/2)*SS; Y=((w-V0)/CELL)*SS
        im=Image.new('L',(NC*SS,64*SS)); d=ImageDraw.Draw(im)
        for i,j,l in p['tris'][:,:3]: d.polygon([(X[i],Y[i]),(X[j],Y[j]),(X[l],Y[l])],fill=1)
        A=np.asarray(im).reshape(64,SS,NC,SS).sum((1,3))>=SS*SS*.35; o[f]=(A.astype(np.uint64)<<np.arange(64,dtype=np.uint64)[:,None]).sum(0)
    return a,o
if __name__=='__main__':
    J=[(an,k) for an in range(8) for k in range(TOP[an]//STEP[an]+1)]; B=np.zeros((8,48,24,NC),np.uint64); print(len(J),max(j[1] for j in J))
    with Pool(4) as p:
        for (an,k),o in p.imap_unordered(one,J): B[an,k]=o
    B.tofile('/srv/gw/mask.bin')
    # check against the pixel counts of tab.py
    R=pickle.load(open('/srv/gw/tab.p','rb')); e=[]
    for (an,t,f),tot,A,_ in R[::9]:
        for s in (1,-1): pass
        c=sum(bin(int(q)).count('1') for q in B[an,round(t/STEP[an]),(f*2)%24])*(CELL/.01116)**2; c2=sum(bin(int(q)).count('1') for q in B[an,round(t/STEP[an]),(-f*2)%24])*(CELL/.01116)**2; e.append((tot/c,tot/c2))
    e=np.array(e); print(e.mean(0),e.std(0)); print((B[6]&(np.uint64(1)<<np.uint64(63))).any(),(B[:,:,:,0]|B[:,:,:,-1]).any())
