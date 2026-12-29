import sys; sys.argv=['x','1','1']
from jp import *; import glob
D={}
for f in glob.glob('jp_*.p')+glob.glob('gs_*.p'):
    for w in pickle.load(open(f,'rb')): D[(w[1][1:4],w[1][5][:3])]=(w[1][6],w[2],w[3])
D=sorted(D.values(),key=lambda d:d[1]); rng.shuffle(D)
for l,c,t in D[:34]:
    Q=replay(l); e,a=Q.z.eye[:],Q.z.at[:]; s_,m,_=pscene(Q); d=fast(s_,np.array(e,np.float32),np.array(a,np.float32),m); w,p=Q.yaw(); q=pose_of(Q.m)
    X=[]
    for k in (0,1):
        dx,dz=PM[k][0]-e[0],PM[k][1]-e[2]; u=wr(math.atan2(dx,dz)-w); X.append(round(128-128*math.tan(u)/math.tan(math.radians(15))/(4/3),2))
    print('M1 sim',d.clr[0],d.tot[0],'px',d.px[0],'wide',d.wide[0],d.wctr[0],'game',c[0],t[0],'| M2 sim',d.clr[1],d.tot[1],'game',c[1],t[1],'x',X,'ph',q[0][1])
