from el import *; import ctypes as ct
FL=ct.CDLL('/tmp/w/emu/rast2.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float)
ST={}
for k in range(4): ST.update(pickle.load(open('/tmp/w/hv%d.p'%k,'rb')))
terr=ST.pop('terrain'); keep=[]; NM=[0]
def loc(tr,pos,yaw):
    c,s=math.cos(yaw),math.sin(yaw); v=tr.astype('f8')-pos; x=v[...,0]*c-v[...,2]*s; z=v[...,0]*s+v[...,2]*c; return np.stack([x,v[...,1],z],-1).astype('f4').copy()
def addm(a): keep.append(a); FL.setm(NM[0],a.ctypes.data_as(fp),len(a)); NM[0]+=1; return NM[0]-1
def Q(i): u=getpk(P0,i); return np.array(u[1:4]),u[4]
PA,YA=Q(0); PK,YK=Q(1); PD,YD=Q(2)
ME={};MR={}
for (a,t),v in ST.items():
    g=v[0][-2] if len(v[0])>1 else v[0][0]
    # last pokemon is D (first render = group -2 => 156 tris)
    (ME if a=='e' else MR)[round(t/.8) if a=='e' else t]=addm(loc(g[1],PD,YD))
gK=[g for g in ST[('e',200.)][0] if len(g[1])>400][0]; MK=addm(loc(gK[1],PK,YK))
T=terr[0]; mn,mx=T.min(1),T.max(1); q=(mx[:,0]>-2500)&(mn[:,0]<2500)&(mx[:,2]>-2000)&(mn[:,2]<3000); TT=T[q].copy(); TC=(np.array(terr[1])[q]&0x400!=0).astype('u1').copy()
FL.sett(TT.ctypes.data_as(fp),len(TT),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
FL.settol.argtypes=[ct.c_double]; FL.setk.argtypes=[ct.c_double]; FL.sete.argtypes=FL.setoff.argtypes=[ct.c_double]*2; FL.setk(.4); FL.sete(0,0)
FL.eval2.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,ct.POINTER(ct.c_int),dp,ct.POINTER(ct.c_int),ct.POINTER(ct.c_ubyte)]
def ev(E,yaw,pit,mons,dbg=None):
    """mons: [(model, pos, yaw)]"""
    n=len(mons); E=np.array(E,'f8'); s=(ct.c_int*n)(*[m[0] for m in mons]); D=np.array([[*m[1],m[2]] for m in mons],'f8'); o=(ct.c_int*(5*n))()
    FL.eval2(E.ctypes.data_as(dp),yaw,pit,n,s,D.ctypes.data_as(dp),o,dbg); return np.array(o).reshape(n,5)
r10=lambda x:int((x+5)/10)*10
def sc(o,pose):
    """pose per mon: main allowed only where pose>0"""
    R=[]
    for w,cw,px,cl,ce in o:
        tot=w*px//cw if cw else w*4; f=.2+.8*(min(cl,768)-4)/764 if cl>=4 else 0; v=min(1,cl/tot) if tot else 0; R.append((cl,v,f,ce,tot))
    c=[i for i in range(len(o)) if R[i][3] and R[i][1]>=.65 and pose[i] is not None]
    if not c: return 0,0,None,R
    m=max(c,key=lambda i:R[i][0]); cl,v,f,ce,_=R[m]
    if not pose[m]: return 0,0,m,R
    return 2*(r10(r10(f*1000)*v)+pose[m])+sum(r10(r10(R[i][2]*1000)*R[i][1]) for i in range(len(o)) if i!=m and pose[i] is not None), 2000*f*v+2*pose[m]+sum(1000*R[i][2]*R[i][1] for i in range(len(o)) if i!=m and pose[i] is not None),m,R
def f1(q):
    m,c,yaw,pit,ta,td=q; M=[(ME[min(337,round(ta/.8))],PA,YA),(ME[round(td/.8)],PD,YD)]; po=[1200,1200]
    if ta>=140: M.append((MK,PK,YK)); po.append(None)
    return sc(ev(eye(m,c),yaw,pit,M),po)
