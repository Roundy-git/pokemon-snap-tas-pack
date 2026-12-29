import sys; sys.path.insert(0,'/tmp/w/emu')
import ctypes as ct,pickle,numpy as np,math,struct
from oracle import *
L=ct.CDLL('/tmp/w/libjy.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int); keep=[]
JM={}
for k in(0,1): JM.update(pickle.load(open('/tmp/w/jm%d.p'%k,'rb')))
TR=JM.pop('terrain0'); JM.pop('terrain1',0)
J=[(159.238037109375,-1699.4937744140625,1396.93017578125,3.2039899826049805),(-85.031005859375,-1699.4680,853.4130859375,.5299789905548096)]
def loc(tr,pos,yaw):
    c,s=math.cos(yaw),math.sin(yaw); v=tr.astype('f8')-pos; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; return np.stack([x,v[...,1],z],-1).astype('f4').copy()
KEY=[(5,float(i)) for i in range(120)]+[k for k in JM if k[0]!=5]
P0=sv[0xabe0:0xabe0+0x3a0]
for i,k in enumerate(KEY):
    g=JM[k][0][0][1]; m=loc(g,np.array(J[0][:3]),J[0][3]); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m))
T=TR[0].astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
A=pickle.load(open('/tmp/w/rail.p','rb')); u=[0]+[i for i in range(1,len(A)) if A[i][0]>A[i-1][0]+1e-7]
ms=np.array([A[i][0] for i in u],'f8'); ev=np.array([A[i][1] for i in u],'f8').copy(); 
RNG=ms<.95; ms=ms[RNG].copy(); ev=ev[RNG].copy(); assert len(ms)<1024; L.setrail(ms.ctypes.data_as(dp),ev.ctypes.data_as(dp),len(ms))
L.eye.argtypes=[ct.c_double,dp]; L.score.restype=ct.c_double; L.score.argtypes=[ct.c_int,dp,ip,ip,dp]; L.search.argtypes=[ct.c_int,ct.c_ulonglong]+[ct.c_double]*3+[ct.c_int]*4+[dp,ct.c_int]
def eye(m,b=0): E=(ct.c_double*3)(); L.eye(m,E); return [E[0],E[1]+b,E[2]]
def score(a,q,st): q=np.array(q,'f8'); s=(ct.c_int*3)(*st); o=(ct.c_int*15)(); r=(ct.c_double*1)(); v=L.score(a,q.ctypes.data_as(dp),s,o,r); return v,r[0],np.array(o).reshape(3,5)
def search(a,seed,secs,lo,hi,mode=0,egg=-1,it=1500,cap=2000): o=np.zeros((cap,10)); n=L.search(a,seed,secs,lo,hi,120,mode,egg,it,o.ctypes.data_as(dp),cap); return o[:n]
def photo(a,q,s0,s1,E=None,extra=()):
    m,yaw,pit=q[:3]; E=E or eye(m,q[9] if len(q)>9 else q[3]); p=setf(P0,8,*E,E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw)); l=[a,1-a]; S=[int(s0),int(s1)]
    for j,i in enumerate(l): an,t=KEY[S[i]]; p=p[:0x20+24*j]+struct.pack('>I5f',(124<<19)|(an<<13)|(17 if an==5 else 0),t,*J[i])+p[0x38+24*j:]
    return p
