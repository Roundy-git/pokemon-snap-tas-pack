import sys; sys.argv=['x']
from vis import *
import pickle, itertools
def reaim(p,y,pt):
    e=struct.unpack('>3f',p[8:20]); return setf(p,8,*e,e[0]+20*math.cos(pt)*math.sin(y),e[1]+20*math.sin(pt),e[2]+20*math.cos(pt)*math.cos(y))
def ya(p):
    f=struct.unpack('>6f',p[8:32]); d=[f[3+i]-f[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/math.dist(f[:3],f[3:]))
def grid(p,Y,PT):
    K=[(y,t) for y in Y for t in PT]; R=prun([reaim(p,*k) for k in K]); return sorted(((r['score'],round(k[0],4),round(k[1],4),r['same'],r['clr'][:3],r['tot'][:3]) for k,r in zip(K,R)),key=lambda x:-x[0])
if __name__=='__main__':
    D=pickle.load(open(sys.argv[1] if len(sys.argv)>1 else 'phr.p','rb'))
    for T,p in D.items():
        r=prun([p])[0]; print(T,ya(p),r['score'],r['same'])
        G=grid(p,[-.75+.03*i for i in range(20)],[-.12+.03*i for i in range(14)]); b=G[0]
        G=grid(p,[b[1]+.01*i for i in range(-3,4)],[b[2]+.01*i for i in range(-3,4)]); print(G[:2])
