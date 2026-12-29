import sys; sys.path[:0]=['/tmp/w/emu','/srv/st']
from oracle import *
import math,itertools
def view(p,yw,pt):
    f=struct.unpack('>6f',p[8:32]); d=500; return setf(p,20,f[0]+d*math.cos(pt)*math.sin(yw),f[1]+d*math.sin(pt),f[2]+d*math.cos(pt)*math.cos(yw))
def gv(p):
    f=struct.unpack('>6f',p[8:32]); d=[f[i+3]-f[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
if __name__=='__main__':
    X=pickle.load(open('X_%s.p'%sys.argv[1],'rb')); p=X['photo']; print('view',gv(p)); r1=float(sys.argv[2]); r2=.03845; i1,i2=int(sys.argv[3]),int(sys.argv[4]); y0,p0=gv(p)
    def mk(k1,k2,vy=0,vp=0):
        a=getpk(p,i1); b=getpk(p,i2); q=setpk(p,i1,yaw=a[4]-r1*k1,t=(a[0]-.7*k1)%93); q=setpk(q,i2,yaw=b[4]-r2*k2,t=(b[0]-.7*k2)%93); return view(q,y0+vy,p0+vp)
    K=[(a,b,0,0) for a in range(-14,60,3) for b in range(-14,40,4)]
    def go(K): r=prun([mk(*k) for k in K]); z=sorted(zip([x['score'] for x in r],K,[x['clr'][:4] for x in r]),reverse=True); return z
    z=go(K); print(z[:8]); K=[(a,b,y,q) for a,b,_,_ in [x[1] for x in z[:16]] for y in (-.12,-.08,-.04,0,.04,.08,.12) for q in (-.12,-.08,-.04,0,.04,.08)]
    z=go(K); print(*z[:10],sep='\n')
