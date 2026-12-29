import sys; sys.path.insert(0,'/tmp/w/emu'); sys.path.insert(0,'/tmp/w')
import ctypes as ct,pickle,numpy as np,math,struct
from oraclev import *; import traj
L=ct.CDLL('/tmp/w/libge.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int); keep=[]
GM={}
for k in range(4): GM.update(pickle.load(open('/tmp/w/gm%d.p'%k,'rb')))
TR=GM['terrain0']; [GM.pop('terrain%d'%k) for k in range(4)]
P0=sv[0x5fc0:0x5fc0+0x3a0]; _,bx,by,bz,byaw=getpk(P0,1)
KEYS=sorted(GM); KI={k:i for i,k in enumerate(KEYS)}
def loc(tr,pos,yaw):
    c,s=math.cos(yaw),math.sin(yaw); v=tr.astype('f8')-pos; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; return np.stack([x,v[...,1],z],-1).astype('f4').copy()
for i,k in enumerate(KEYS):
    m=loc(GM[k][0][2][0],np.array([bx,by,bz]),byaw); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m))
T=TR[0].astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy()
# keep terrain near
mn,mx=T.min(1),T.max(1); q_=(mx[:,2]>-4000)&(mn[:,2]<1500)&(mx[:,0]>3000)&(mn[:,0]<8000); T=T[q_].copy(); TC=TC[q_].copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
RT={0:.7,5:.7,1:.5,3:.5,4:.5}
def mk(a,t):
    s=.35 if a in(0,5) else .5; c=[k for k in KEYS if k[0]==a]; return KI[min(c,key=lambda k:abs(k[1]-t))]
def table(TJ,wall):
    D={}
    ys=[x[2] for x in TJ]
    for j in range(len(TJ)):
        n,P,y,t,a=TJ[j]
        if a==0: break
        D[n]=(a,t,*P,y)
        n2,P2,y2,t2,a2=TJ[j+1]
        if a2==a and t2>t and a2!=0: D[n+1]=(a,(t+t2)/2,*[(p+q)/2 for p,q in zip(P,P2)],y+((y2-y+math.pi)%(2*math.pi)-math.pi)/2)
        else: D[n+1]=(a,t+RT[a],*P2,y2) if a2!=0 else (a,t,*P,y)
    S=[D[n]+(n,) for n in sorted(D)]
    w=TJ[-1]; S+=[(0,.35*i,*w[1],w[2],1000+i) for i in range(86)]
    return S
SA=table(traj.A,0); SB=table(traj.B,0); NA=len(SA)-86; NB=len(SB)-86
for i,S in enumerate((SA,SB)):
    m=np.array([mk(s[0],s[1]) for s in S],'i4'); x=np.array([s[2:6] for s in S],'f8'); keep+= [m,x]; L.sets(i,len(S),m.ctypes.data_as(ip),x.ctypes.data_as(dp))
# eye surface
G=np.arange(.835,2.05,.0025); EG=[]; BOB=[]
for c in(0,25,50,75,100):
    l=pickle.load(open('/tmp/w/lat_%d.p'%c,'rb')); m=np.array([q[1]+q[2] for q in l])-0; p=np.array([[q[4][0]+(4000 if q[1]==2 else 0),q[4][1],q[4][2]] for q in l]); s=np.array([q[0] for q in l],'f8')
    m=m-1; G1=np.arange(.835,1.05,.0025); k=(m>.80)&(m<1.06); m,p,s=m[k],p[k],s[k]
    u=np.linspace(-1,1,len(m)); best=None
    for w in np.linspace(2*math.pi/260,2*math.pi/90,400):
        X=np.stack([u**i for i in range(6)]+[np.sin(w*s),np.cos(w*s)],1); f,res,_,_=np.linalg.lstsq(X,p[:,1],rcond=None); r=((X@f-p[:,1])**2).sum()
        if best is None or r<best[0]: best=(r,w,f)
    r,w,f=best; amp=math.hypot(f[-1],f[-2]); yb=np.stack([u**i for i in range(6)],1)@f[:6]; BOB.append((round((r/len(m))**.5,2),round(2*math.pi/w,1),round(amp,1)))
    EG.append(np.stack([np.interp(G1,m,p[:,0]),np.interp(G1,m,yb),np.interp(G1,m,p[:,2])],1))
EGA=np.array(EG).copy(); L.sete3.argtypes=[dp,ct.c_int,ct.c_int,ct.c_double,ct.c_double]; L.sete3(EGA.ctypes.data_as(dp),5,EGA.shape[1],.835,.0025)
L.eyeat.argtypes=[ct.c_double]*3+[dp]; L.score.restype=ct.c_double; L.score.argtypes=[ct.c_int,dp,ip,ip,dp]
L.search.argtypes=[ct.c_int,ct.c_ulonglong,ct.c_double,dp,dp,ip,ip,ct.c_int,ct.c_double,dp,ct.c_int]
da=lambda v:(ct.c_double*len(v))(*v); ia=lambda v:(ct.c_int*len(v))(*[int(x) for x in v])
def eye(m,c,b): E=da([0,0,0]); L.eyeat(m,c,b,E); return list(E)
def score(a,q,st): o=ia([0]*10); r=da([0]); v=L.score(a,da(q),ia(st),o,r); return v,r[0],np.array(o).reshape(2,5)
def search(a,seed,secs,lo,hi,r0,r1,it=2500,T0=15.,cap=5000):
    o=np.zeros((cap,12)); n=L.search(a,seed,secs,da(lo),da(hi),ia(r0),ia(r1),it,T0,o.ctypes.data_as(dp),cap); return o[:n]
def photoE(E,yaw,pit,sa,sb,a=1):
    p=setf(P0,8,*E,E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw))
    l=[sa,sb] if a==0 else [sb,sa]
    for i,s in enumerate(l): p=p[:0x20+24*i]+struct.pack('>I5f',(74<<19)|(s[0]<<13),s[1],*s[2:6])+p[0x38+24*i:]
    return p
def photo(a,o):
    m,c,b,yaw,pit=o[:5]; s=SA[int(o[5])],SB[int(o[6])]; return photoE(eye(m,c,b),yaw,pit,*s,a=a)
