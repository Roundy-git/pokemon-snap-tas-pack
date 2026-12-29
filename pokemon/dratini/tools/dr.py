import sys; sys.path.insert(0,'/tmp/w/emu')
import ctypes as ct,pickle,numpy as np,math,struct
from oraclev import *
L=ct.CDLL('/srv/me/libdr.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int); D_=lambda a:a.ctypes.data_as(dp)
HD={}
for k in range(4): HD.update(pickle.load(open('/tmp/w/dm%d.p'%k,'rb')))
import glob
for q in glob.glob('/tmp/w/dn?.p'): HD.update(pickle.load(open(q,'rb')))
terr=HD.pop('terrain'); keep=[]; B=sv[0xdb00:0xdb00+0x3a0]; pD=getpk(B,1); fD=getpk(B,0)
def loc(tr,pos,yaw):
    c,s=math.cos(yaw),math.sin(yaw); v=tr.astype('f8')-pos; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; return np.stack([x,v[...,1],z],-1).astype('f4').copy()
KEY=sorted(HD); GI=0
for i,k in enumerate(KEY):
    m=loc(HD[k][0][GI][0],np.array(pD[1:4]),pD[4]); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m))
RG={a:(min(i for i,k in enumerate(KEY) if k[0]==a),max(i for i,k in enumerate(KEY) if k[0]==a)) for a in(0,1,2)}
T=terr[0].astype('f4').copy(); TC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
EY=pickle.load(open('/srv/me/eye.p','rb')); ks=sorted({k[0] for k in EY if (k[0],.25) in EY})
pv=np.array([EY[(p,.5)]['p']-6 for p in ks]); ev=np.array([[EY[(p,l)]['eye'] for l in(0.,.25,.5,.75,1.)] for p in ks],'f8'); L.seteye(D_(pv),D_(ev),len(ks))
L.eye.argtypes=[ct.c_double,ct.c_double,dp]
def eye(p,l): E=(ct.c_double*3)(); L.eye(p,l,E); return list(E)
L.sc.restype=ct.c_double; L.sc.argtypes=[dp,ct.c_double,ct.c_double,dp,ct.c_double,ct.c_int,ct.c_int,ip,dp]
def sc(E,yaw,pit,D,fy,s0,s1):
    E=np.array(E,'f8');D=np.array(D,'f8');w=(ct.c_int*10)();r=(ct.c_double*1)(); v=L.sc(D_(E),yaw,pit,D_(D),fy,s0,s1,w,r); return v,r[0],list(w)
L.bounds.argtypes=[dp,dp,ct.c_double]; L.search.argtypes=[ct.c_ulonglong,ct.c_double]+[ct.c_int]*5+[dp,ct.c_int]
FXP=(-5568.94,-199.5,40.86)
def photo(E,yaw,pit,D,fy,s0,s1):
    p=setf(B,8,*E,E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw)); a,t=KEY[s0]; b,u=KEY[s1]
    return p[:0x20]+struct.pack('>I5f',(147<<19)|(a<<13)|(38+a),t,*D)+struct.pack('>I5f',(147<<19)|(b<<13)|(38+b),u,*FXP,fy)+p[0x50:]
def look(p): q=struct.unpack('>6f',p[8:0x20]); d=[q[i+3]-q[i] for i in range(3)]; return q[:3],math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20)))
def row(o,my=-188.4): # search row -> photo
    E=eye(o[0],o[1]); E[1]+=o[2]; return photo(E,o[3],o[4],(o[5],my,o[6],o[7]),o[8],int(o[9]),int(o[10]))
