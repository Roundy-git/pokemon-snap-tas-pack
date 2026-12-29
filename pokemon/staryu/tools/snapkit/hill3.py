import sys; k=int(sys.argv[1]); secs=float(sys.argv[2]); mode=sys.argv[3]; sys.argv0=sys.argv; sys.argv=['x','1','1','ea60.sh']
import time,fin2; from fin2 import *
YL,YH=float(sys.argv0[4]),float(sys.argv0[5])
rng=np.random.default_rng(k)
Zs=[-5734,-5689,-5594,-5511,-5433,-5347,-5237,-5100,-4400]; Ys=[223,214,196,177,164,150,131,100,100]
hy=lambda z: float(np.interp(z,Zs,Ys)) if z>-5734 else 223-(z+5734)*.2
p0=O[0][3]
def idx(p): return [i for i in range(3) for w in struct.unpack('>I',p[0x20+24*i:0x24+24*i]) if w>>19==79 and w&255!=157][0]
def info(p):
    return [(i,[struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19,(struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>13)&63,struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]&255],getpk(p,i)) for i in range(3)]
from gm import ground
W0=np.array([6000,0,-3500.])
def mk1(g):
    # g: T,m,yaw,pit,0, x,z,ry,a,t
    p=mkp(g[:5]); i=idx(p); x,z=g[5],g[6]
    p=setpk(p,i,x=x-W0[0],y=float(ground(x,z)[0]),z=z-W0[2],yaw=g[7]%(2*math.pi),t=g[9])
    w=struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]; w=(w&~(63<<13))|(int(g[8])<<13); return p[:0x20+24*i]+struct.pack('>I',w)+p[0x24+24*i:]
def val(z):
    c=sorted(z['clr'][:3]); return z['score']+min(c[1],60)*.3+max(sorted(z['px'][:3])[1],0)*.02
if __name__=='__main__' or True:
    o=[q for q in O if q[0]==6058][0]; s=o[1]; A0=np.array([6058,s['m'],s['yaw'],s['pit'] if 'pit' in s else s['pit'],0.])
    S=np.array([4,.003,.01,.01,0,40,40,.4,0,8]); t0=time.time(); P=[]; N=[]
    box={'up':(5880,6200,-5950,-5350),'old':(5780,5920,-4520,-4440),'mid':(5800,6150,-5350,-4500),'p1':(6165,6169,-5911,-5907),'p2':(6020,6060,-5800,-5750),'p3':(6090,6130,-5830,-5780)}[mode]
    for _ in range(180):
        N.append(np.r_[A0+rng.normal(size=5)*np.array([4,.002,.006,.006,0]),rng.uniform(box[0],box[1]),rng.uniform(box[2],box[3]),rng.uniform(YL,YH),rng.integers(0,5),rng.uniform(0,60)])
    n=0
    while time.time()-t0<secs:
        for g in N: g[0]=min(Ts[-1],max(Ts[0],g[0])); g[5]=min(box[1],max(box[0],g[5])); g[6]=min(box[3],max(box[2],g[6])); g[9]=max(0,g[9]); g[7]=min(YH,max(YL,g[7]))
        r=prun([mk1(g) for g in N],n=1); n+=len(N); P+=[(val(z),z['score'],g,z['clr'][:3],z['px'][:3]) for g,z in zip(N,r)]; P.sort(key=lambda a:-a[0]); P=P[:80]; N=[]
        while len(N)<60:
            if rng.random()<.15: q=P[0][2].copy(); q[5]=rng.uniform(box[0],box[1]); q[6]=rng.uniform(box[2],box[3]); q[7]=rng.uniform(YL,YH)
            else: q=P[min(len(P)-1,int(rng.exponential(10)))][2].copy()
            q=q+S*10**(-1.5*rng.random())*rng.normal(size=10)*(rng.random(10)<.5)
            if rng.random()<.1: q[8]=rng.integers(0,5); q[9]=rng.uniform(0,60)
            N.append(q)
    print(mode,k,'evals',n); [print(p[1],p[3],p[4],p[2].round(4).tolist()) for p in P[:4]]
    pickle.dump(P,open('hill_%s%d.p'%(mode,k),'wb'))
