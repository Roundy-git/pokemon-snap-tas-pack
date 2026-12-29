from o4 import *
from ctypes import *
SL=CDLL('/tmp/mg/libsim.so'); SL.gnd.restype=c_double; SL.gnd.argtypes=[c_double]*2
_h=GH.astype('f8').copy(); _t=GT.astype('i4').copy(); DP=POINTER(c_double); IP=POINTER(c_int)
SL.setg.argtypes=[DP,IP,c_int,c_int,c_double,c_double]; SL.setg(_h.ctypes.data_as(DP),_t.ctypes.data_as(IP),len(gz),len(gx),float(gx[0]),float(gz[0]))
AN=['move','idle','pulse','run','hit','react']
OUT=np.zeros((600,3,6))
def g(x,z): v=SL.gnd(x,z); return None if v<-1e8 else v
def sim(P,ap,N=330):
    J=(c_int*3)(); ar=(c_int*3)(); ld=c_int(); p=(c_double*9)(*P); a=(c_double*(3*len(ap)))(*[v for r in ap for v in r])
    n=SL.sim(p,a,len(ap),N,OUT.ctypes.data_as(DP),J,ar,byref(ld)); return n,ld.value,list(J),list(ar)
ST={'ride':[-1063,-1115,3.76,-954,-684,1.3,-499,-437,0.],     # plain ride, M2 scared
    'm1':[-796,-1469,0,-954,-684,1.3,-499,-437,0.],           # M1 scared too
    'none':[-1063,-1115,3.76,-1682,-885,0,-499,-437,0.]}
def lay(n,ld,J,k,tm=.7,pose='hit'):
    s=OUT[k]; x,z,y,a,t,stt=s[ld]; G=g(x,z)
    if G is None: return None
    if pose!='hit': pose,tm=AN[int(a)],t%60
    M=[(pose,tm,x,G,z,y)]
    for i in range(3):
        if i==ld: continue
        X,Z,Y,a,t,stt=s[i]
        if stt==5: M.append((pose,tm,X,G+115,Z,y)); continue
        h=g(X,Z)
        if h is None: return None
        M.append((AN[int(a)],t%60,X,h,Z,Y))
    return M
PG=np.arange(.12,.5835,.001); EG=np.array([eyeat(p) for p in PG])
RATE=.00046
_gh=np.where(_t==0x7f6633,_h,_h)
def scare(k,p,ps):
    # steps in which someone not flying is within 250 of the cart
    j=np.arange(k+1); pp=np.maximum(ps,p-RATE*(k-j)); e=EG[np.clip(((pp-.12)*1000).round().astype(int),0,len(EG)-1)]; o=OUT[:k+1]; bad=0
    X=o[:,:,0]; Z=o[:,:,1]; Y=_gh[((Z-gz[0])/20).round().astype(int).clip(0,len(gz)-1),((X-gx[0])/20).round().astype(int).clip(0,len(gx)-1)]
    d2=(X-e[:,None,0])**2+(Z-e[:,None,2])**2+(Y-e[:,None,1]+100)**2
    return int(((d2<251**2)&(o[:,:,5]<4)).sum())
PSM={'ride':.318,'m1':.50,'none':.22}
def ev6(q,st='ride',na=2,pose='hit',DM=215,PM=.56):
    ap=[(-1300+q[4+3*j]*1200,-1400+q[5+3*j]*1150,0 if j==0 else 48+int(q[6+3*j]*130)) for j in range(na)]
    for a in ap:
        if g(a[0],a[1]) is None: return -3000,None
    n,ld,J,ar=sim(ST[st],ap); m=sum(v>=0 for v in J)
    if ld<0: return -2500,None
    if m<2: return -2000,None
    k0=max(J); k=int(k0+q[3]*(n-1-k0)); M=lay(n,ld,J,k,pose=pose)
    if M is None: return -1500,None
    if k<ap[-1][2]+28: return -1400,None
    if OUT[k][ld][5]!=2: return -1300,None
    p=.24+q[0]*(PM-.24); E=eyeat(p); dx,dz=M[0][2]-E[0],M[0][4]-E[2]; D=math.sqrt(dx*dx+dz*dz+(M[0][3]-E[1]+100)**2)
    if D<DM: return D-DM-800,None
    if D>420: return -380-D,None
    ps=min(p,.23+q[-1]*(PSM[st]-.23)) if st!='none' else min(p,.2)
    sc=scare(k,p,ps)
    if sc: return -390-3*sc,None
    yaw=math.atan2(dx,dz)+(q[1]-.5)*.6; h=math.hypot(dx,dz); pit=math.atan2(E[1]-M[0][3]-60,h)+(q[2]-.5)*.6
    if pit>.785 or pit<-.39: return -500,None
    a=(tuple(E),yaw,pit,M); return score(*a,want=0)[1],(a,k,p,D,ap,ld,J,ps)
def go(seed,secs,st,na,pose,DM):
    rng=np.random.default_rng(seed); t0=time.time(); B=[]; nd=5+3*na
    while time.time()-t0<secs:
        Q=rng.random((400,nd)); s=[ev6(q,st,na,pose,DM)[0] for q in Q]; i=int(np.argmax(s)); q,v=Q[i],s[i]; b=(v,q)
        for i in range(3000):
            c=np.clip(q+rng.normal(size=nd)*(.2*.9988**i+.0015)*(rng.random(nd)<.35),0,1); w=ev6(c,st,na,pose,DM)[0]
            if w>=v or rng.random()<math.exp((w-v)/(50*.9985**i+.01)):
                q,v=c,w
                if v>b[0]: b=(v,c.copy())
        B.append(b)
    return sorted(B,key=lambda r:-r[0])
if __name__=='__main__':
    terrain(False); seed=int(sys.argv[1]); st=sys.argv[2]; na=int(sys.argv[3]); pose=sys.argv[4]; DM=float(sys.argv[5]); secs=float(sys.argv[6])
    B=go(seed,secs,st,na,pose,DM); pickle.dump((st,na,pose,DM,B),open('o6_%s%d%s_%d.p'%(st,na,pose,seed),'wb')); print('##',st,na,pose,len(B))
    for v,q in B[:4]:
        r=ev6(q,st,na,pose,DM)[1]
        if r is None: continue
        a,k,p,D,ap,ld,J,ps=r; terrain(True); s=score(*a); terrain(False)
        print(int(v),s[0],'ps%.3f p%.3f D%d k%d yaw %.2f pit %.2f'%(ps,p,D,k,a[1],a[2]),'ap',[[round(x) for x in z] for z in ap],'lead M%d'%(ld+1),'J',J,[(m[0],[round(x) for x in m[2:5]],round(float(m[5]),1)) for m in a[3]],s[2][:,3].tolist())
