import ctypes as ct
from gdg import *
FL=ct.CDLL('/tmp/w/emu/rast.so'); dp=ct.POINTER(ct.c_double)
ST={}
for k in range(4): ST.update(pickle.load(open('/tmp/w/gst%d.p'%k,'rb')))
terr=ST.pop('terrain'); ST={(k[0],round(k[1],1)):v for k,v in ST.items()}
if os.environ.get('ODD','1')=='1':
    for k in range(4): ST.update(pickle.load(open('/tmp/w/gso%d.p'%k,'rb')))
KEYS=sorted(ST); KI={k:i for i,k in enumerate(KEYS)}; keep=[]
_,ax,ay,az,ayaw=getpk(B0,0); c,s=math.cos(ayaw),math.sin(ayaw)
for i,k in enumerate(KEYS):
    v=ST[k][0].astype('f8')-[ax,ay,az]; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; a=np.stack([x,v[...,1],z],-1).astype('f4').copy(); keep.append(a); FL.setm(i,a.ctypes.data_as(ct.POINTER(ct.c_float)),len(a))
TT=terr[0].copy(); TC=(np.array(terr[1])&0x400!=0).astype('u1').copy()
mn,mx=TT.min(1),TT.max(1); q_=(mx[:,2]>-1500)&(mn[:,2]<200)&(mx[:,0]>500)&(mn[:,0]<2600); print('terrain',q_.sum(),len(TT),file=sys.stderr); TT=TT[q_].copy(); TC=TC[q_].copy()
FL.sett(TT.ctypes.data_as(ct.POINTER(ct.c_float)),len(TT),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
FL.settol.argtypes=[ct.c_double]; FL.setk.argtypes=[ct.c_double]; FL.sete.argtypes=FL.setoff.argtypes=[ct.c_double]*2
FL.settol(1e-9); FL.setk(.4); FL.sete(0,0)
FL.eval.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,dp,ct.POINTER(ct.c_int),ct.POINTER(ct.c_ubyte)]
def feval(E,yaw,pit,si,D,dbg=None):
    E=np.array(E,'f8'); D=np.array(D,'f8'); o=(ct.c_int*15)(); FL.eval(E.ctypes.data_as(dp),yaw,pit,si,D.ctypes.data_as(dp),o,dbg); return np.array(o).reshape(3,5)
PT=[1000,750,800,750,750,800,1000,350,200,100,50,10]
def r10(x): return int((x+5)/10)*10
def score(o,D,yaw):
    R=[]
    for w,cw,px,cl,ce in o:
        w,cw,px,cl,ce=int(w),int(cw),int(px),int(cl),int(ce); tot=w*px//cw if cw else w*4; f=(.2+.8*(min(cl,768)-4)/764) if cl>=4 else 0; v=min(1,cl/tot) if tot else 0; R.append((cl,v,f,ce))
    m=max(range(3),key=lambda i:R[i][0] if R[i][3] and R[i][1]>=.65 else -1); cl,v,f,ce=R[m]
    if not ce or v<.65: return 0,0,m,R
    a=(D[m][3]-(yaw+math.pi))%(2*math.pi); a=min(a,2*math.pi-a); p=PT[min(11,int(math.degrees(a)/15))]
    q=[r10(int((x[2]*1000+5)/10)*10*x[1]) if x[0]>=4 else 0 for x in R]; sm=[1000*x[2]*x[1] for x in R]
    return 2*(500+q[m]+p)+sum(q)-q[m], 2*(500+sm[m]+p)+sum(sm)-sm[m],m,R
def ring(th,y=GY,dy=(0,0,0),R=300.): return [[RC[0]+R*math.sin(th+k*2*math.pi/3),y,RC[1]+R*math.cos(th+k*2*math.pi/3),0.] for k in range(3)]
