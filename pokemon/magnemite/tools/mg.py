import sys; sys.path[:0]=['/tmp/w/bz','/tmp/mg']
import ctypes as ct,pickle,numpy as np,math
from ph import photo
L=ct.CDLL('/tmp/mg/libr.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ub=ct.POINTER(ct.c_ubyte); keep=[]
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
KD={}
for k in range(4): KD.update(pickle.load(open('/tmp/mg/k%d.p'%k,'rb')))
TR=KD.pop('terrain'); T=TR[0].astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy()
IX={}; TM={}
for n,((a,t),v) in enumerate(sorted(KD.items())):
    m=v.astype('f4').copy(); keep.append(m); L.setm(n,m.ctypes.data_as(fp),len(m)); IX[(a,t)]=n; TM.setdefault(a,[]).append(t)
TM={a:np.array(v) for a,v in TM.items()}
def st(a,t): v=TM[a]; return IX[(a,float(v[np.abs(v-t).argmin()]))]
def snapt(a,t): v=TM[a]; return float(v[np.abs(v-t).argmin()])
def terrain(on): L.sett(T.ctypes.data_as(fp),len(T) if on else 0,TC.ctypes.data_as(ub))
terrain(True)
L.eval2.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,ct.POINTER(ct.c_int),dp,ct.POINTER(ct.c_int),ub]
POSE={'hit':1200,'react':800}
FR=[1000,750,800,750,750,800,1000,350,200,100,50,10]
def cnt(eye,yaw,pit,M,dbg=None):
    n=len(M); o=(ct.c_int*(5*n))(); D=np.array([[x,y,z,w] for a,t,x,y,z,w in M],'f8'); E=np.array(eye,'f8'); s=(ct.c_int*n)(*[st(a,t) for a,t,*_ in M])
    L.eval2(E.ctypes.data_as(dp),yaw,pit,n,s,D.ctypes.data_as(dp),o,dbg); return np.array(o).reshape(n,5)
def tot(w,c,px): return int(w)*int(px)//int(c) if c else int(w)*4
def score(eye,yaw,pit,M,want=None):
    """returns score, soft score, counts. want: index that must be the main"""
    o=cnt(eye,yaw,pit,M); n=len(M); T_=[tot(*r[:3]) for r in o]; b=None
    for lo in (0,1):  # centre & >=.65 first, then centre & lower
        for i in range(n):
            f=o[i,3]/T_[i] if T_[i] else 0
            if o[i,3]>=12 and f>=.2 and o[i,4]>0 and (f>=.65)==(lo==0) and (b is None or o[i,3]>o[b,3]): b=i
        if b is not None: break
    if b is None or (want is not None and b not in (want if isinstance(want,tuple) else (want,))): return 0,(o[want if isinstance(want,int) else want[0] if want else 0,3]*.01),o
    a=M[b][0]
    if a=='pulse': return 0,0,o
    v=min(768,o[b,3]); vis=(.2+.8*(v-4)/764); f=min(1.,o[b,3]/T_[b])
    if f<.6: return 0,f,o
    po=POSE.get(a)
    if po is None:
        dw=(M[b][5]-(yaw+math.pi)+math.pi)%(2*math.pi)-math.pi; po=FR[min(11,int(abs(dw)*180/math.pi/15))]
    s=(vis*1000*f+po)*2
    for i in range(n):
        if i!=b and o[i,3]>=4 and T_[i]>0: v=min(768,o[i,3]); s+=(.2+.8*(v-4)/764)*1000*min(1.,o[i,3]/T_[i])
    return int(s//10*10),s,o
