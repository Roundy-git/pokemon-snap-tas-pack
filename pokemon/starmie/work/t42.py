from B import *
import pickle,time,random
import numpy as np
w=int(sys.argv[1]); R=pickle.load(open('t39.p','rb')); random.seed(w); e=Biz('t42_%d'%w,secs=80); e.step(); t0=time.time(); OUT=[]
def cam(e):
    c=cart(e); d=np.array(c['at'])-c['eye']; return c['T'],float(np.arctan2(d[0],d[2])),float(np.arctan2(d[1],np.hypot(d[0],d[2])))
K2=[86,86,85,87][w]; GR=[(x,y) for y in ([-15,-13,-17,-11,-19],[-15,-14,-16,-12,-18],[-8,-10,-6,-12,-4],[-22,-20,-24,-18,-26])[w] for x in(-30,-29,-31,-28,-32,-27,-33,-34)]; b,par=R[0]; src,a,m,gap,ln=par; on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); n0,want,camv=b[1],b[6],b[-1]
def inp(n): return ('R' if n in on else '')+(' Z' if n>=100 else ''),(-100 if 50<=n<78 else 0),(100 if 50<=n<K2 else 0)
e.load('/srv/bz/w/R%d.State'%src)
for n in range(160): e.step(*inp(n))
e.save('/srv/bz/w/W%d.State'%w); gy=want[0]-camv[0]; gp=want[1]-camv[1]; k=0; corr=[0,0]
while time.time()-t0<52:
    ty,tp=(gy+corr[0],gp+corr[1]) if k<2 else (gy+corr[0]+random.uniform(-.03,.03),gp+corr[1]+random.uniform(-.03,.022)); F=10
    x=int(np.clip(round(-ty/.0451*127/F),-127,127)); y=int(np.clip(round(tp/.0238*127/F),-127,127))
    if k>=len(GR): break
    x,y=GR[k]
    dn=[1,2,1,1][w]; e.load('/srv/bz/w/W%d.State'%w); I=[]
    for n in range(160,n0+1+dn+12):
        u,sx,sy=inp(n); 
        if 162<=n<162+F: sx,sy=x,y
        if n==n0+1+dn: u+=' A'
        if n==n0+1+dn: v=cam(e)
        e.step(u,sx,sy); I.append((u,sx,sy))
    if k==0: corr=[want[0]-v[1],want[1]-v[2]]
    OUT.append((bytes(e.rd(0x800B0598+3*0x3a0,0x3a0)),par,x,y,dn,v,I)); k+=1
e.close(); pickle.dump((b,par,OUT),open('t42_%d.p'%w,'wb'))
