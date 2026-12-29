import sys; sys.path.insert(0,'/tmp/w/emu')
import ctypes as ct,pickle,numpy as np,struct,math
from oracle import *
FL=ct.CDLL('/tmp/w/emu/rast1.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int)
B=sv[0xa840:0xa840+0x3a0]; ST={}; keep=[];keep2=[]
for k in range(4): ST.update(pickle.load(open('/tmp/w/sx%d.p'%k,'rb')))
P0=getpk(B,0)
for k in sorted(ST):
    g=[x for x in ST[k][0] if x[0]==0xa000000][0]; t,ax,ay,az,yw=getpk(ST[k][2],0); v=g[1].astype('f8')-[ax,ay,az]; c,s=np.cos(yw),np.sin(yw)
    mc=((np.array(g[2])&0x400)!=0).astype('u1').copy(); keep2.append(mc); FL.setmc(k,mc.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
    a=np.stack([v[...,0]*c-v[...,2]*s,v[...,1],v[...,0]*s+v[...,2]*c],-1).astype('f4').copy(); keep.append(a); FL.setm(k,a.ctypes.data_as(fp),len(a))
MESH=keep[:]
G=ST[0][0]; T4=G[0][1].astype('f4'); C4=((np.array(G[0][2]))&0x400!=0).astype('u1')
def setter(T,C):
    T=np.ascontiguousarray(T,'f4').copy(); C=np.ascontiguousarray(C,'u1').copy(); keep.extend([T,C]); FL.sett(T.ctypes.data_as(fp),len(T),C.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
FL.settol.argtypes=FL.setk.argtypes=[ct.c_double]; FL.sete.argtypes=FL.setoff.argtypes=[ct.c_double]*2; FL.setk(.4); FL.sete(0,0); setter(T4,C4)
def evn(Q,D):
    """Q rows ex ey ez yaw pit k syaw ; D rows x y z"""
    Q=np.ascontiguousarray(Q,'f8'); o=np.zeros((len(Q),5),'i4'); D=np.ascontiguousarray(np.broadcast_to(D,(len(Q),3)),'f8')
    for i in range(len(Q)):
        d=(ct.c_double*4)(*D[i],Q[i,6]); FL.ev1(Q[i].ctypes.data_as(dp),ct.c_double(Q[i,3]),ct.c_double(Q[i,4]),int(Q[i,5]),d,o[i].ctypes.data_as(ip),None)
    return o
def score(o,pose=1300):
    w,cw,px,cl,ce=[o[:,i].astype('i8') for i in range(5)]
    tot=np.where(cw>0,w*px//np.maximum(cw,1),w*4); f=np.where(cl>=4,.2+.8*(np.minimum(cl,768)-4)/764,0); prox=np.floor((f*1000+5)/10)*10
    v=np.minimum(1,cl/np.maximum(tot,1)); v=np.floor(v*10000+.5)/10000; s=np.floor((v*prox+5)/10)*10
    return np.where((ce>0)&(v>=.6),2*(s+pose),s+pose), tot
def mk(q,D,base=B):
    e=np.array(q[:3]); y,p=q[3],q[4]; d=np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)]); r=setf(base,8,*e,*(e+20*d))
    return setpk(r,0,x=D[0],y=D[1],z=D[2],yaw=q[6],t=q[5]*.65)
