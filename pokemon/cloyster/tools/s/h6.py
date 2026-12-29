import sys,os; os.environ['LIB']='sim4.so'; A0=sys.argv[:]; sys.argv=['x','7','1']
from S2 import *
from F import fr,job
import oracle
O_=O
def phr(r,b):   # real record -> photo bytes
    E=np.array(r['eye'])-O_; d=20*np.array([math.cos(b[1])*math.sin(b[0]),math.sin(b[1]),math.cos(b[1])*math.cos(b[0])]); p=oracle.setf(P0,8,*E,*(E+d)); mi=int(b[5]); L=[mi]+[i for i in range(3) if i!=mi]
    for n in range(12):
        if n<3:
            i=L[n]; x,y,z,yaw,t=r['m'][i+1]; bb=struct.pack('>I5f',0x02d82000,round((t%60)*2)/2,x-2000,y,z-2500,(yaw+b[2+i]*math.pi/30)%6.28318)
        else: bb=struct.pack('>I5f',0xfff80000,0,0,0,0,0)
        p=p[:0x20+24*n]+bb+p[0x38+24*n:]
    return p
if __name__=='__main__':
    import multiprocessing as mp
    R=pickle.load(open(A0[1],'rb')); lo,hi,st=map(int,A0[2].split(',')); MG=eval(A0[3]); it=int(A0[4]); J=[(R[i],m,g,s,it) for i in range(lo,hi,st) for m,g in MG for s in(1,2)]
    with mp.Pool(4) as p: X=p.map(job,J,1)
    G=oracle.prun([phr(j[0],x[3]) for j,x in zip(J,X)]); T={}
    for j,x,r in zip(J,X,G): T.setdefault((j[0]['i'],j[1],j[2]),[]).append((r['score'],round(x[0]),r['clr'][:3],x[3].round(3).tolist()))
    for k in sorted(T): print(k,max(T[k]))
