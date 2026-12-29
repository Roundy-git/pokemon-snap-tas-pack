import sys; sys.path.insert(0,'/tmp/w/emu')
import ctypes as ct,pickle,numpy as np,math,struct
L=ct.CDLL('/tmp/w/libks.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int)
KK={}
for k in range(4): KK.update(pickle.load(open('/tmp/w/kk%d.p'%k,'rb')))
terr=KK.pop('terrain'); keep=[]
def loc(tr,pos,yaw):
    c,s=math.cos(yaw),math.sin(yaw); v=tr.astype('f8')-pos; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; return np.stack([x,v[...,1],z],-1).astype('f4').copy()
for (a,t),v in KK.items():
    m=loc(v[0][0][1],np.array([1468.03,54.9421272277832,505.630859375]),-3.401979923248291); keep.append(m); L.setm(int(a*80+round(t*2)),m.ctypes.data_as(fp),len(m))
T=terr[0].astype('f4').copy(); TC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); keep+=[T,TC]
L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
r0=pickle.load(open('/tmp/w/rl0.p','rb')); r1=pickle.load(open('/tmp/w/rl100.p','rb'))
def rl(r): return [(x[0]+x[1],x[3]) for x in r if x[0]==1 and x[1]>.301]
A=rl(r0);B=rl(r1); ms=np.array([a[0] for a in A]); bm=np.array([b[0] for b in B]); 
u=np.r_[True,np.diff(ms)>1e-7]; ms=ms[u]; a0=np.array([a[1] for a in A])[u]; ub=np.r_[True,np.diff(bm)>1e-7]; b1=np.array([b[1] for b in B])[ub]; bm=bm[ub]
b1=np.stack([np.interp(ms,bm,b1[:,k]) for k in range(3)],1); a0=a0.astype('f8').copy(); ms=ms.astype('f8').copy()
L.setrail(ms.ctypes.data_as(dp),a0.ctypes.data_as(dp),b1.ctypes.data_as(dp),len(ms))
L.score.restype=ct.c_double; L.score.argtypes=[ct.c_int,dp,ip,dp]; L.climb.restype=ct.c_double; L.height.restype=ct.c_double; L.height.argtypes=[ct.c_int,ct.c_double,ct.c_int,ip]
L.search.argtypes=[ct.c_int,ct.c_ulonglong,ct.c_double,ct.c_int]+[ct.c_double]*4+[ct.c_int,dp,ct.c_int]
L.climb.argtypes=[ct.c_int,dp,ct.c_int,ct.c_int]+[ct.c_double]*4
def score(mi,q):
    q=np.array(q,'f8'); o=(ct.c_int*30)(); r=(ct.c_double*1)(); s=L.score(mi,q.ctypes.data_as(dp),o,r); return s,r[0],np.array(o).reshape(6,5)
def h(i,s,T): p=ct.c_int(); return L.height(i,s,int(T),ct.byref(p)),p.value
def eye(m,c): E=(ct.c_double*3)(); L.eye.argtypes=[ct.c_double,ct.c_double,dp]; L.eye(m,c,E); return list(E)
def search(mi,seed,secs,mode,Tlo,Thi,mlo=1.31,mhi=1.995,it=1500,cap=400):
    out=np.zeros((cap,12)); n=L.search(mi,seed,secs,mode,Tlo,Thi,mlo,mhi,it,out.ctypes.data_as(dp),cap); return out[:n]
KP=[(1500,1133.52,-.810056),(-481.07,1102.9,-4.896),(1233.03,841.814,3.766),(903.194,960.968,4.702),(1468.03,505.631,-3.40198),(-617.478,-619.419,3.004)]
def photo(mi,q,anim=1,t=None):
    from oracle import sv,setf
    m,c,yaw,pit,T=q[:5]; T=int(T+.5); E=eye(m,c); at=[E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw)]
    p=setf(sv[0x1ae0:0x1ae0+0x3a0],8,*E,*at)
    for j,i in enumerate([mi]+[k for k in range(6) if k!=mi]):
        y=h(i,q[5+i],T)[0]; p=p[:0x20+24*j]+struct.pack('>I5f',(14<<19)|(anim<<13),(T//2%80)*.5 if t is None else t,KP[i][0],y,KP[i][1],KP[i][2])+p[0x38+24*j:]
    return p
