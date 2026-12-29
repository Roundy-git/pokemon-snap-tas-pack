import sys; sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'/tmp/w/emu')
import ctypes as ct,pickle,numpy as np,math,os
from vis import *; import gmap
L=ct.CDLL('/tmp/w/libp3.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int); D_=lambda a:a.ctypes.data_as(dp)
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
G0,G1,GS=2200,1900,4
if not os.path.exists('/tmp/w/h3.npy'):
    H=np.full((400,400),-999,'f4')
    for j in range(400):
        for i in range(400):
            g=gmap.ground(G0+4*i,G1+4*j)
            if g and g[1] not in BAD: H[j,i]=g[0]
    from scipy import ndimage as nd
    lab,n=nd.label(H>-900); sz=nd.sum(H>-900,lab,range(1,n+1)); print([(k+1,int(v),nd.find_objects(lab)[k]) for k,v in enumerate(sz)]); a,b=4,5
    np.save('/tmp/w/h3.npy',np.stack([np.where(lab==a,H,-999),np.where(lab==b,H,-999)]).astype('f4'))
H=np.load('/tmp/w/h3.npy').copy(); L.setg.argtypes=[fp]+[ct.c_double]*3; L.setg(H[0].ctypes.data_as(fp),G0,G1,GS); L.setg2(H[1].ctypes.data_as(fp)); L.setsep.argtypes=[ct.c_double]; L.setsep(150)
from scipy import ndimage as nd
ER=float(os.environ.get('ER','0'))
if ER:
    for k in(0,1): d=nd.distance_transform_edt(H[k]>-900)*GS; H[k][d<ER]=-999
    L.setg(H[0].ctypes.data_as(fp),G0,G1,GS); L.setg2(H[1].ctypes.data_as(fp))
HF=np.load('/tmp/w/hf.npy'); L.setf(HF.ctypes.data_as(fp))
ne=sum(k[0]==5 for k in ST); L.setst(0,ne,0,ne)
L.score.restype=ct.c_double; L.score.argtypes=[dp,ip,dp]; L.search.argtypes=[ct.c_ulonglong,ct.c_double,ct.c_int,dp,ct.c_int]; L.eye.argtypes=[ct.c_double,ct.c_double,dp]
def eye(m,c): E=(ct.c_double*3)(); L.eye(m,c,E); return list(E)
def score(q): q=np.array(q,'f8'); o=(ct.c_int*15)(); r=(ct.c_double*1)(); v=L.score(D_(q),o,r); return v,r[0],np.array(o).reshape(3,5).tolist()
def search(seed,secs,it=2500,cap=300): o=np.zeros((cap,24)); n=L.search(seed,secs,it,D_(o),cap); return o[:n]
def full(q,who):
    q=np.array(q[:16]); E=eye(q[0],q[1]); h=float(H[int(who==0)][int((q[5]-G1)/GS+.5),int((q[4]-G0)/GS+.5)]); q[2]+=math.atan2(q[4]-E[0],q[5]-E[2]); q[3]+=math.atan2(h+50-E[1],math.hypot(q[4]-E[0],q[5]-E[2])); return q
def ph(q,who):
    q=full(q,who); M=[]
    for i in range(3):
        x,z,yw,s=q[4+4*i:8+4*i]; a=ST[int(s*ne)]; M.append((a[0],a[1],x,float(H[int(i==who)][int((z-G1)/GS+.5),int((x-G0)/GS+.5)]),z,yw,83))
    return photo(eye(q[0],q[1]),q[2],q[3],M)
