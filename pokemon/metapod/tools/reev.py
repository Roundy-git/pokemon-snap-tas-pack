import sys; sys.argv=['x','1','1']
from fin import *
import glob; from multiprocessing import Pool
from lib import record
def rec(e,w,p,Q,n4,j,l): 
    T=[float(Q[0][1]),j*.5%40,float(Q[2][1]),n4*.5%40]
    return record(3,3,np.array(e,np.float32),at_of(np.array(e,np.float32),w,p),[dict(id=11,anim=Q[k][0],time=T[k],pos=(PM[k][0],Q[k][2],PM[k][1]),yaw=PM[k][2]) for k in range(4)])
O=[]
for f in glob.glob('f2_*.p'):
    n4=int(f.split('_')[1])
    for o in pickle.load(open(f,'rb')): O.append((n4,o))
O.sort(key=lambda a:-a[1][0]); O=O[:32]
def f(i):
    n4,o=O[i]; v=o[2][0]; l=v[5]; best=(0,)
    for j in (35,36,37,38):
        Q=pose(l[0]+(j-37)//2*0,l[1],j,n4); c=climb(v[4],Q,*v[1],120,random.Random(i)); 
        if c[0]>best[0]: best=(c[0],j,c[1],c[2])
    return i,best
if __name__=='__main__':
    with Pool(4) as p: r=p.map(f,range(len(O)),chunksize=1)
    sys.path.insert(0,'/srv/bz/score'); from score import prun
    R=prun([rec(O[i][1][2][0][4],b[2],b[3],pose(*O[i][1][2][0][5],b[1],O[i][0]),O[i][0],b[1],0) for i,b in r],n=1)
    L=sorted([(q['score'],b[0],b[1],O[i][0],O[i][1][1],O[i][1][2],b[2:],q['clr'][:4],q['tot'][:4]) for (i,b),q in zip(r,R)],key=lambda a:-a[0]); pickle.dump(L,open('reev.p','wb'))
    for a in L[:12]: print(a)
