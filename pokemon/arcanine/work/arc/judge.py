import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from srch import *
sys.path.insert(0,'/srv/bz/score')
import importlib.util
os.environ['SNAPSIM_CACHE']='/srv/sim/s/cache'
from lib import *; from search import *
from score import prun
STEPA={0:5,1:5,2:4,3:2,4:2,5:3,6:1,7:5}; LENA={0:135,1:135,2:40,3:20,4:40,5:90,6:55,7:85}
def gt(an,t): st_=STEPA[an]; return float(min(LENA[an]//st_*st_,int(round(max(t,0)/st_))*st_))
def sceneA(z,ex=False): return [dict(id=59,anim=v.an,time=float(max(v.at,0)) if ex else gt(v.an,v.at),pose=6 if v.an==6 else 52 if v.an==7 else 0,pos=(v.x,v.y,v.z),yaw=v.yaw) for v in z.v]
TE=np.load('/srv/arc/road5.npy'); TE=TE[abs(TE[:,4]-.5)<.01]
ZS=[-2300,-2000,-1700,-1400,-1100,-800,-500,-200,100,400,700,1000]
def teye(e): z=min(ZS,key=lambda q:abs(q-e[2])); k=np.argmin(abs(TE[:,2]-z)); return tuple(TE[k,:3])
def pic(z,floor=0,top=1,seeds=True):
    M=sceneA(z); e=tuple(z.c.eye); k=[i for i,m in enumerate(M) if m['anim']==6]
    if not k: return (0,0,0,0)
    b=(0,)
    for i in k:
        s,m=compose('volcano',z.c.blk,[M[i]]+[M[j] for j in range(3) if j!=i],teye(e)); g=geo2(z)
        r=best_aim(s,m,e,top=top,floor=floor,seeds=[(g[1],g[2])],grid=2.,ring=2) if seeds else best_aim(s,m,e,top=top,floor=floor)
        if r[0]>b[0]: b=(*r,i)
    return b if len(b)>1 else (0,0,0,k[0])
def recA(z,y,p,i):
    M=sceneA(z,True); return record(2,z.c.blk,tuple(z.c.eye),at_of(tuple(z.c.eye),y,p),[M[i]]+[M[j] for j in range(3) if j!=i])
def game(L,rad=(0,)):
    """L: [(z,(tot,y,p,i))] -> game's own scores (best over small aim shifts)"""
    D=[(a*.006,b*.006) for a in (-1,0,1) for b in (-1,0,1)]; R=[recA(z,b[1]+d,b[2]+q,b[3]) for z,b in L for d,q in D]; Q=prun(R,n=4); o=[]
    for k in range(len(L)): q=Q[k*9:k*9+9]; o.append(max(x['score'] for x in q)); 
    return o
if __name__=='__main__':
    F=sorted(glob.glob(sys.argv[1]))[:int(sys.argv[2])]; L=[]
    for f in F: r=pickle.load(open(f,'rb')); n=os.path.basename(f).split('_')[1]; _,z=steps(ld(n),r[1],r[2]); L.append((z,pic(z)))
    for f,(z,b),s in zip(F,L,game(L)): print(os.path.basename(f),'sim',b[0],'GAME',s)
