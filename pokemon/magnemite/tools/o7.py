# plan throws + photo from a scene: scene=(p0, s0[3][8], lead)   actions: na throws (time,yaw,pitch) then ball+photo
from o6 import *
SL.fly.argtypes=[DP,c_double,c_double,DP,DP]
def fly(eye,yaw,pit,cv):
    o=(c_double*8)(); ok=SL.fly((c_double*3)(*eye),yaw,pit,(c_double*3)(*cv),o); return list(o) if ok else None
RT=.00022
PT=np.arange(.2,.584,.0005); ET=np.array([eyeat(p) for p in PT])
def cartpath(p0,N,RT=RT): 
    pp=np.minimum(p0+RT*np.arange(N),.5835); return pp,np.stack([np.interp(pp,PT,ET[:,k]) for k in range(3)],1)
class Scene:
    def __init__(s,p0,s0,lead,N=560,rate=RT):
        s.p0=p0; s.s0=(c_double*24)(*[float(v) for r in s0 for v in r]); s.lead=lead; s.N=N; s.pp,s.E=cartpath(p0,N,rate); s.c=s.E.copy().reshape(-1)
        s.cv=np.gradient(s.E,axis=0)
    def sim(s,ap):
        J=(c_int*3)(); ar=(c_int*3)(); ld=c_int(); sc=c_int(); a=(c_double*(5*len(ap)))(*[v for r in ap for v in r])
        n=SL.sim2(s.s0,s.lead,a,len(ap),s.N,s.c.ctypes.data_as(DP),OUT.ctypes.data_as(DP),J,ar,byref(ld),byref(sc)); return n,ld.value,list(J),list(ar),sc.value
def ev7(S,q,na,T0=20,TW=120,DM=252,YM=1.25):
    th=[];ap=[];t=0
    for j in range(na):
        t=(T0 if j==0 else t+48)+int(q[3*j]*TW); y=(q[3*j+1]*2-1)*math.pi*.999; pt=-.47+q[3*j+2]*1.05; E=S.E[t]; f=fly(E,y,pt,S.cv[t])
        if f is None: return -6000,None
        if not(g(f[5],f[7]) is not None): return -5500,None
        th.append((t,y,pt)); ap.append((t+f[0],f[1],f[3],f[5],f[7]))
    n,ld,J,ar,sc=S.sim(ap); m=sum(v>=0 for v in J)
    if ld<0: return -5000,None
    if m<2: return -4000-min(math.hypot(OUT[n-1][i][0]-OUT[n-1][ld][0],OUT[n-1][i][1]-OUT[n-1][ld][1]) for i in range(3) if J[i]<0),None
    k0=max(max(J),th[-1][0]+48+15 if th else 40)
    if k0>=n-1: return -3000-k0+n,None
    k=int(k0+q[-3]*(n-1-k0))
    if sc and sc<=k+1: return -2500+sc,None
    M=lay(n,ld,J,k)
    if M is None: return -1500,None
    if OUT[k][ld][5]!=2: return -1300-abs(OUT[k][ld][4])*.5,None
    E=S.E[k]; dx,dz=M[0][2]-E[0],M[0][4]-E[2]; D=math.sqrt(dx*dx+dz*dz+(M[0][3]-E[1]+100)**2)
    if D<DM: return D-DM-800,None
    if D>400: return -400-D,None
    yaw=math.atan2(dx,dz)+(q[-2]-.5)*.6; pit=.13+(q[-1]-.5)*.5
    pen=0
    for t,y,pt in th[-1:]:
        dy=abs(wrap2(y-yaw)); pen=max(0,dy-YM)*200
    a=(tuple(E),yaw,pit,M); v=score(*a,want=0)[1]; return v-pen,(a,k,float(S.pp[k]),D,th,ap,ld,J)
def wrap2(a): return (a+math.pi)%(2*math.pi)-math.pi
def go7(S,na,seed,secs,n0=600,it=5000,**kw):
    rng=np.random.default_rng(seed); t0=time.time(); B=[]; nd=3*na+3
    while time.time()-t0<secs:
        Q=rng.random((n0,nd)); s=[ev7(S,q,na,**kw)[0] for q in Q]; i=int(np.argmax(s)); q,v=Q[i],s[i]; b=(v,q)
        for i in range(it):
            if i==it//4 and b[0]<3000 or i==it//2 and b[0]<4500: break
            c=np.clip(q+rng.normal(size=nd)*(.15*.9985**i+.0008)*(rng.random(nd)<.4),0,1); w=ev7(S,c,na,**kw)[0]
            if w>=v or rng.random()<math.exp((w-v)/(60*.9985**i+.01)):
                q,v=c,w
                if v>b[0]: b=(v,c.copy())
        B.append(b)
    return sorted(B,key=lambda r:-r[0])
def show(S,q,na,**kw):
    r=ev7(S,q,na,**kw)[1]
    if r is None: return None
    a,k,p,D,th,ap,ld,J=r; terrain(True); s=score(*a); terrain(False)
    print(s[0],'k%d p%.3f D%d yaw %.2f pit %.2f'%(k,p,D,a[1],a[2]),'thr',[(t,round(float(y),2),round(float(z),2)) for t,y,z in th],'ap',[[round(x) for x in z] for z in ap],'lead M%d'%(ld+1),'J',J,[(m[0],[round(x) for x in m[2:5]],round(float(m[5]),1)) for m in a[3]],s[2][:,3].tolist())
    return r
if __name__=='__main__':
    terrain(False); nm,na,seed,secs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
    i=lambda x,z,y,a=1,t=0,st=0:[x,z,y,a,t,st,0,0]
    SC={'A':(.262,[i(-1063,-1115,3.76),i(-954,-684,1.3),i(-499,-437,0)],-1),
        'B':(.32,[i(-1063,-1115,3.76),i(-670,-720,1.3),i(-670,-720,1.3,1,0,5)],1),   # M2+M3 stacked
        'C':(.32,[i(-900,-900,3.76),i(-900,-900,3.76,1,0,5),i(-499,-437,0)],0)}      # M1+M2 stacked
    S=Scene(*SC[nm]); B=go7(S,na,seed,secs); print('##',nm,na,len(B)); pickle.dump((nm,na,B),open('o7_%s%d_%d.p'%(nm,na,seed),'wb'))
    for v,q in B[:3]: show(S,q,na)
