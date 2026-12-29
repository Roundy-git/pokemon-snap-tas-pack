import sys; sys.path.insert(0,'/tmp/w/emu')
import ctypes as ct,pickle,numpy as np,math,struct
from scipy.interpolate import CubicSpline
from oracle import *
L=ct.CDLL('/tmp/w/libdl3.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int); D_=lambda a:a.ctypes.data_as(dp)
HD={}
for k in range(4): HD.update(pickle.load(open('/tmp/w/hd%d.p'%k,'rb')))
terr=HD.pop('terrain'); keep=[]; P0=sv[0x3b80:0x3b80+0x3a0]; pD=getpk(P0,0)
DG=np.array([[1299.300048828125,455.61279296875,-586.97314453125,5.156000137329102],[*pD[1:5]],[1620.89,455.6,78.334,4.792]],'f8')
def loc(tr,pos,yaw):
    c,s=math.cos(yaw),math.sin(yaw); v=tr.astype('f8')-pos; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; return np.stack([x,v[...,1],z],-1).astype('f4').copy()
ST=sorted(HD); POSE={0:0,1:35,3:160}
for i,k in enumerate(ST):
    m=loc(HD[k][0][0][1],np.array(pD[1:4]),pD[4]); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m)); L.setpose(i,POSE[k[0]])
RG={a:(min(i for i,k in enumerate(ST) if k[0]==a),max(i for i,k in enumerate(ST) if k[0]==a)) for a in(0,1,3)}
T=terr[0].astype('f4').copy(); TC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
def setD(): L.setd(D_(DG))
setD()
R=pickle.load(open('/tmp/w/map2.p','rb')); C={}
for f,k,m,e,_ in R:
    if f<20: continue
    if k in(3,4): C.setdefault(round(m[1],2),{})[round(k+m[0],6)]=(e[0],e[1],e[2]+(4000 if k==4 else 0))
A,B=3.02,4.6; g=np.linspace(A,B,1201); CK=sorted(c for c in C if len(C[c])>20); assert len(CK)==5,(CK)
rail=np.stack([CubicSpline(sorted(C[c]),[C[c][q] for q in sorted(C[c])])(g) for c in CK],1).copy(); L.setrail.argtypes=[dp,ct.c_double,ct.c_double]; L.setrail(D_(rail),A,B)
L.score.restype=ct.c_double; L.score.argtypes=[ct.c_int,ct.c_int,dp,ip,dp]; L.search.argtypes=[ct.c_int,ct.c_int,ct.c_int,ct.c_ulonglong,ct.c_double,ct.c_double,ct.c_double,ct.c_int,dp,ct.c_int]; L.eye.argtypes=[ct.c_double,ct.c_double,dp]
def eye(m,c): E=(ct.c_double*3)(); L.eye(m,c,E); return list(E)
def score(d,s,q): q=np.array(q,'f8'); o=(ct.c_int*5)(); r=(ct.c_double*1)(); v=L.score(d,s,D_(q),o,r); return v,r[0],list(o)
def search(d,s0,s1,seed,secs,lo=3.03,hi=4.3,it=1500,cap=400): o=np.zeros((cap,8)); n=L.search(d,s0,s1,seed,secs,lo,hi,it,D_(o),cap); return o[:n]
NOP=setpk(P0,2,y=-3000.)
def ph(d,s,E,yaw,pit,base=NOP):
    p=setf(base,8,*E,E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw)); a,t=ST[s]
    return p[:0x20]+struct.pack('>I5f',(50<<19)|(a<<13)|POSE[a],t,*DG[d])+p[0x38:]
def photo(d,s,q,base=NOP): return ph(d,s,eye(q[0],q[1]),q[2],q[3],base)
def look(p): q=struct.unpack('>6f',p[8:0x20]); d=[q[i+3]-q[i] for i in range(3)]; return q[:3],math.atan2(d[0],d[2]),math.asin(d[1]/20)
L.setk(.4); L.setc.argtypes=[ct.c_double]*3
L.climb.restype=ct.c_double; L.climb.argtypes=[ct.c_int,ip,dp,ct.c_int,ct.c_ulonglong,ct.c_int,ct.c_int]
