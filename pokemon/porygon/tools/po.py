import sys; sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'/tmp/w/emu')
import ctypes as ct,pickle,numpy as np,math,os
from vis import *; import gmap
L=ct.CDLL('/tmp/w/libpo.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int); D_=lambda a:a.ctypes.data_as(dp)
PM={}
for k in range(4): PM.update(pickle.load(open('/tmp/w/pg%d.p'%k,'rb')))
terr=PM.pop('terrain'); keep=[]; ST=sorted((k for k in PM if PM[k] is not None),key=lambda k:({5:0}.get(k[0],1),k)); ID={k:i for i,k in enumerate(ST)}
W4_=np.array(W4,'f4')
for i,k in enumerate(ST): m=PM[k].copy(); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m))
tT=(terr[0]+W4_).astype('f4').copy(); tC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); keep+=[tT,tC]; L.sett(tT.ctypes.data_as(fp),len(tT),tC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
c0,c1=[pickle.load(open('/tmp/w/%s.p'%f,'rb')) for f in('cp0','cp1')]
MM=np.linspace(3.7,5.0,400); rail=np.stack([np.stack([np.interp(MM,[t[0] for t in c],[t[2][j] for t in c]) for j in range(3)],1) for c in(c0,c1)],1).copy()
L.setrail.argtypes=[dp,ct.c_int,ct.c_double,ct.c_double]; L.setrail(D_(rail),400,3.7,5.0); L.setlim.argtypes=[ct.c_double]*3
BAD={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
if not os.path.exists('/tmp/w/hg.npy'):
    H=np.full((400,400),-999,'f4')
    for j in range(400):
        for i in range(400):
            g=gmap.ground(2200+2*i,1190+2*j)
            if g and g[1] not in BAD: H[j,i]=g[0]
    np.save('/tmp/w/hg.npy',H)
H=np.load('/tmp/w/hg.npy'); L.setg.argtypes=[fp]+[ct.c_double]*3; L.setg(H.ctypes.data_as(fp),2200,1190,2)
p2=np.array([P2[2],P2[3],P2[4],P2[5]],'f8'); L.setp2(D_(p2),ID[(7,30.)])
ne=sum(k[0]==5 for k in ST); L.setst(0,ne,0,ne)
L.score.restype=ct.c_double; L.score.argtypes=[dp,ip,dp]; L.search.argtypes=[ct.c_ulonglong,ct.c_double,ct.c_int,dp,ct.c_int]; L.eye.argtypes=[ct.c_double,ct.c_double,dp]
def eye(m,c): E=(ct.c_double*3)(); L.eye(m,c,E); return list(E)
def score(q): q=np.array(q,'f8'); o=(ct.c_int*15)(); r=(ct.c_double*1)(); v=L.score(D_(q),o,r); return v,r[0],np.array(o).reshape(3,5).tolist()
def search(seed,secs,it=2500,cap=300): o=np.zeros((cap,20)); n=L.search(seed,secs,it,D_(o),cap); return o[:n]
def gy(x,z): return float(H[int((z-1190)/2+.5),int((x-2200)/2+.5)])
def ph(q):
    a=ST[int(q[7]*ne)]; b=ST[int(q[11]*ne)]
    return photo(eye(q[0],q[1]),q[2],q[3],[(a[0],a[1],q[4],gy(q[4],q[5]),q[5],q[6],83),(b[0],b[1],q[8],gy(q[8],q[9]),q[9],q[10],83),P2])
