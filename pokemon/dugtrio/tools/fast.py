import ctypes as ct
from dg import *
FL=ct.CDLL('/tmp/w/emu/rast.so'); dp=ct.POINTER(ct.c_double)
ST={}
for k in range(4): ST.update(pickle.load(open('/tmp/w/states%d.p'%k,'rb')))
terr=ST.pop('terrain'); DU=[getpk(B0,i) for i in DUG]  # t,x,y,z,yaw
_,ax,ay,az,ayaw=DU[0]; KEYS=sorted(ST); KI={k:i for i,k in enumerate(KEYS)}; keep=[]
c,s=math.cos(ayaw),math.sin(ayaw)
for i,k in enumerate(KEYS):
    v=ST[k][0].astype('f8')-[ax,ay,az]; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; a=np.stack([x,v[...,1],z],-1).astype('f4').copy(); keep.append(a); FL.setm(i,a.ctypes.data_as(ct.POINTER(ct.c_float)),len(a))
T=terr[0]; mn,mx=T.min(1),T.max(1); q=(mx[:,0]>-300)&(mn[:,0]<2600)&(mx[:,2]>-1500)&(mn[:,2]<4000); TT=T[q].copy(); TC=(np.array(terr[1])[q]&0x400!=0).astype('u1').copy()
FL.sett(TT.ctypes.data_as(ct.POINTER(ct.c_float)),len(TT),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
D=np.array([[u[1],u[2],u[3],u[4]] for u in DU],'f8').copy(); FL.settol.argtypes=[ct.c_double]
FL.eval.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,dp,ct.POINTER(ct.c_int),ct.POINTER(ct.c_ubyte)]
def feval(E,yaw,pit,si,dbg=None):
    E=np.array(E,'f8'); o=(ct.c_int*15)(); FL.eval(E.ctypes.data_as(dp),yaw,pit,si,D.ctypes.data_as(dp),o,dbg); return np.array(o).reshape(3,5)
def rnd10(x): return int((x+5)/10)*10
def score(o,an,smooth=False):
    """o rows: wide,cenw,px,clr,ctr -> (score, smooth)"""
    R=[]
    for w,cw,px,cl,ce in o:
        tot=w*px//cw if cw else w*4; f=(.2+.8*(min(cl,768)-4)/764) if cl>=4 else 0; v=min(1,cl/tot) if tot else 0; R.append((cl,v,f,ce))
    m=max(range(3),key=lambda i:R[i][0] if R[i][3] and R[i][1]>=.65 else -1); cl,v,f,ce=R[m]
    if not ce or v<.65: return 0,0,m
    sz=rnd10(int((f*1000+5)/10)*10*v); same=sum(rnd10(int((R[i][2]*1000+5)/10)*10*R[i][1]) for i in range(3) if i!=m)
    return 2*sz+2000+same, 2000*f*v+2000+sum(1000*R[i][2]*R[i][1] for i in range(3) if i!=m), m
FL.setk.argtypes=[ct.c_double]; FL.sete.argtypes=FL.setoff.argtypes=[ct.c_double]*2; FL.setk(.4); FL.sete(0,0)
PT=[1000,750,800,750,750,800,1000,350,200,100,50,10]
ANK={a:[KI[k] for k in KEYS if k[0]==a] for a in(0,1,3)}
def fs(p):
    """p=(mt,cp,yaw,pit,an,idx) -> score, smooth, o"""
    E=eye(p[0],p[1])[:3]; k=ANK[p[4]][p[5]]; o=feval(E,p[2],p[3],k); s,sm,m=score(o,p[4])
    if s and p[4]==0:
        a=(D[m][3]-(p[2]+math.pi))%(2*math.pi); a=min(a,2*math.pi-a); q=PT[min(11,int(math.degrees(a)/15))]; s+=2*(q-1000); sm+=2*(q-1000)
    return s,sm,o
def topar(p): return p[:5]+(KEYS[ANK[p[4]][p[5]]][1],)
