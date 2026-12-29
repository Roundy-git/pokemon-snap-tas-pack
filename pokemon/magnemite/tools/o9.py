from o6 import *
_h=GH.astype("f8").copy(); _t=GT.astype("i4").copy(); R_=np.load('rails.npz'); SS=CDLL('/tmp/mg/libs3.so'); SS.gnd.restype=c_double; SS.gnd.argtypes=[c_double]*2
SS.setg.argtypes=[DP,IP,c_int,c_int,c_double,c_double]; SS.setg(_h.ctypes.data_as(DP),_t.ctypes.data_as(IP),len(gz),len(gx),float(gx[0]),float(gz[0]))
rE=R_['E'].astype('f8').copy(); rH=R_['H'].astype('f8').copy(); rR=R_['R'].astype('f8').copy()
SS.setr.argtypes=[DP,DP,DP,c_int]; SS.setr(rE.ctypes.data_as(DP),rH.ctypes.data_as(DP),rR.ctypes.data_as(DP),len(rH))
LO=2500;HI=4600;NM=2200; import o6; O3=np.zeros((NM,3,6)); o6.OUT=O3; OUT=O3; CT=np.zeros((NM,6)); AP=np.zeros((8,5))
lay=o6.lay
def wr(a): return (a+math.pi)%(2*math.pi)-math.pi
i_=lambda x,z,y,a=1,t=0,st=0:[x,z,y,a,t,st,0,0]
SPAWN=[i_(-1063,-1115,3.76),i_(-1682,-885,0),i_(-499,-437,0)]
class Sc:
    def __init__(s,st,s0,lead=-1,N=1700): s.st=(c_double*4)(*st); s.s0=(c_double*24)(*[float(v) for r in s0 for v in r]); s.lead=lead; s.N=N; s.raw=(st,s0,lead)
    def run(s,legs,c0=None):
        st=s.st if c0 is None else (c_double*4)(s.st[0],c0,s.st[2],s.st[3])
        J=(c_int*3)(); ar=(c_int*3)(); ld=c_int(); fl=(c_int*3)(); L_=(c_double*(4*len(legs)))(*[float(v) for r in legs for v in r])
        n=SS.sim3(st,s.s0,s.lead,L_,len(legs)-1,s.N,O3.ctypes.data_as(DP),CT.ctypes.data_as(DP),AP.ctypes.data_as(DP),J,ar,byref(ld),fl); return n,ld.value,list(J),list(ar),list(fl)
def dec(S,q,na,o):
    t=0; legs=[]
    for j in range(na):
        w=q[1+4*j:5+4*j]; t=(o['T0']+w[0]*o['TW0'] if j==0 else t+48+w[0]*w[0]*o['TW']); legs.append((int(t),1.571+(w[1]*2-1)*o['Y'],-.46+w[2]*1.0,w[3]*o['SL']))
    legs.append((1e9,1.571+(q[-3]*2-1)*o['Y'],0,0)); return legs
OP=dict(T0=20,TW0=700,TW=260,Y=1.5,SL=150,DM=252,fc=True)
def decw(S,q,na,o):
    t=0; legs=[]
    for j in range(na):
        w=q[1+4*j:5+4*j]; t+=2+int(w[0]*o['TW']); legs.append((t,1.571+(w[1]*2-1)*o['Y'],9,300))
    legs.append((1e9,1.571+(q[-3]*2-1)*o['Y'],0,0)); return legs
def decaw(S,q,na,o):
    legs=dec(S,q,1,o)[:1]; t=legs[0][0]+17
    for j in range(1,na):
        w=q[1+4*j:5+4*j]; t+=2+int(w[0]*o['TW']); legs.append((t,1.571+(w[1]*2-1)*1.2,9,300))
    legs.append((1e9,1.571+(q[-3]*2-1)*o['Y'],0,0)); return legs
def ev(S,q,na,o=OP):
    way=o.get('way'); legs=(decaw if way==2 else decw if way else dec)(S,q,na,o); n,ld,J,ar,fl=S.run(legs,q[0] if o['fc'] else None)
    if n<0: return -7000,None
    m=sum(v>=0 for v in J); tl=AP[na-1][0] if na else 0
    if ld<0: return -5000,None
    if m<2:
        i=[i for i in range(3) if i!=ld and J[i]<0][0]; return -4000-min(900,float(np.hypot(O3[:n,i,0]-O3[:n,ld,0],O3[:n,i,1]-O3[:n,ld,1]).min())),None
    k0=max(max(J),(legs[0][0]+63 if way==2 else o['K0']) if way else (legs[-2][0]+48+15) if na else 40)
    if k0>=n-1: return -3000-min(900,k0-n),None
    k=int(k0+q[-1]*(n-1-k0))
    if O3[k][ld][5]!=2: return -2000-(500 if O3[k][ld][5] in(6,7) else 0),None
    M=lay(n,ld,J,k)
    if M is None: return -1500,None
    E=CT[k]; dx,dz=M[0][2]-E[0],M[0][4]-E[2]; D=math.sqrt(dx*dx+dz*dz+(M[0][3]-E[1]+100)**2)
    if D>420: return -400-min(D,900),None
    ey=abs(wr(CT[k-14][5]-legs[-1][1]))
    if ey>.12: return -300-ey*50,None
    w=abs(wr(legs[-1][1]-math.atan2(dx,dz)))
    if w>.35: return -w*60,None
    a=((E[0],E[1],E[2]),legs[-1][1],.02+q[-2]*.3,M); return score(*a,want=0)[1],(a,k,D,legs,J,ld,fl)
def anneal(S,na,seed,secs,o=OP,n0=1500,it=9000,q0=None,s0=.15):
    rng=np.random.default_rng(seed); t0=time.time(); B=[]; nd=1+4*na+3
    while time.time()-t0<secs:
        if q0 is None:
            Q=rng.random((n0,nd)); s=[ev(S,q,na,o)[0] for q in Q]; i=int(np.argmax(s)); q,v=Q[i],s[i]
        else: q=q0[rng.integers(len(q0))]; v=ev(S,q,na,o)[0]
        b=(v,q.copy())
        for i in range(it):
            if q0 is None and (i==it//5 and b[0]<LO or i==it//2 and b[0]<HI): break
            c=np.clip(q+rng.normal(size=nd)*(s0*.9992**i+.0006)*(rng.random(nd)<.3),0,1); w=ev(S,c,na,o)[0]
            if w>=v or rng.random()<math.exp((w-v)/(60*.9992**i+.01)):
                q,v=c,w
                if v>b[0]: b=(v,c.copy())
        B.append(b)
    return sorted(B,key=lambda r:-r[0])
def show(S,q,na,o=OP):
    v,r=ev(S,q,na,o)
    if r is None: return
    a,k,D,legs,J,ld,fl=r; terrain(True); s=score(*a); terrain(False)
    print(s[0],'c0 %.2f k%d p%.3f c%.2f D%d eye %s yaw %.2f pit %.2f'%(q[0],k,CT[k][3],CT[k][4],D,[round(x) for x in CT[k][:3]],a[1],a[2]),'thr',[(t,round(y,2),round(z,2),round(w)) for t,y,z,w in legs[:-1]],'ap',[[round(x) for x in z] for z in AP[:1 if o.get('way')==2 else 0 if o.get('way') else na]],'lead M%d J %s flee %s'%(ld+1,J,fl),[(m[0],[round(x) for x in m[2:5]],round(float(wr(m[5])),1)) for m in a[3]],s[2][:,3].tolist()); return r
if __name__=='__main__':
    terrain(False); na,seed,secs,p0=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); S=Sc((p0,.1,float(np.interp(p0,R_['P'],rH)),0.),SPAWN)
    B=anneal(S,na,seed,secs); pickle.dump((na,p0,B),open('o9_%d_%d.p'%(na,seed),'wb')); print('##',na,seed,len(B),[int(b[0]) for b in B[:8]])
    for v,q in B[:2]: show(S,q,na)
