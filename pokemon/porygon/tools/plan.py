exec(open('/tmp/w/pipe.py').read(),globals())
def fbase():
    "forward yaw of the rail here (settled view assumed) -> list facing index 0 fwd,1 left(+90),2 back,3 right(-90)"
    return FW.y
class FW: y=.5
QT=math.pi/2
def seqN(net,N):
    "N turns with net quarter turns (+1 = C_Left). None if impossible"
    net=(net+1)%4-1
    if (N-abs(net))%2 or N<abs(net): return None
    if net==2: return ['C_Left']*2+['C_Right','C_Left']*((N-2)//2)
    if net==0: return (['C_Right','C_Left']*(N//2))
    a='C_Left' if net>0 else 'C_Right'; b='C_Right' if net>0 else 'C_Left'
    return [a]+[b,a]*((N-1)//2)
def dop(sq,hint=0,hy=0):
    for k,b in enumerate(sq):
        if k<len(sq)-1: stp(b); run(15)
        else:
            stp(b); run(5)
            for j in range(10): stp('',-78*hint,hy)
def sst(): return (st.sx,st.sy,CD.t)
def rst(s): st.sx,st.sy,CD.t=s
def aimto(kind,tx,tz,rs,rtol,Tmin,mt=80):
    LT.T=None
    for j in range(mt):
        if kind=='ball':
            q=who(tx)[2]; EE=info()[2]; d=math.hypot(q[0]-EE[0],q[2]-EE[2]); X=q[0]+(q[0]-EE[0])/d*tz; Z=q[2]+(q[2]-EE[2])/d*tz
        else: X,Z=tx,tz
        m,p,ay,dr=aimstep(X,Z); 
        ok=m<rtol if rs is None else (st.r is not None and math.hypot(st.r[0]-rs[0],st.r[2]-rs[1])<rtol)
        if ok and tk()-CD.t>=46 and tk()>=Tmin: return j,round(m),st.r and [round(v) for v in st.r[:3]]
    return None
def act(nm,kind,tx,tz,Tmin,Tmax,rs=None,rtol=14,f0=None,fs=(0,1,2,3),lam=.075,tries=3,off=.0):
    """f0: facing index now (view may be off centre after an aim). waits by turns, aims, throws. best m-lam*cp"""
    f0=FW.f if f0 is None else f0; S0='zz'+tag; sv(S0+'0'); s0=sst(); fw=-.436+4.06*(P()[0]-4.0115+.0004*max(0,(Tmin-tk())/16));  best=None; t0=tk()
    q=who(tx)[2] if kind=='ball' else None; b=bear(*( (q[0],q[2]) if q else (tx,tz)))
    for f in fs:
        fy=fw+QT*(f if f<3 else -1); d=wr(b-fy)
        if abs(d)>1.4: continue
        h=1 if d>.12 else -1 if d<-.12 else 0; n=0; Nmax=int((Tmax-t0-8)/16)
        for N in range(Nmax,-1,-1):
            sq=seqN(((f-f0+1)%4)-1,N)
            if sq is None: continue
            if t0+16*N+8+max(0,abs(d)-.35)/.0265>Tmax: continue
            n+=1
            if n>tries: break
            ld(S0+'0'); rst(s0); dop(sq,h); r=aimto('ball' if kind=='ball' else 'A',tx,tz,rs,rtol,Tmin)
            if r is None or tk()>Tmax: print('   ',nm,'f',f,'N',N,'late' if r else 'miss',tk()); continue
            p=P(); c=p[0]-lam*min(p[1],1); print('   ',nm,'f',f,'N',N,tk(),p[:2],r,round(c,4))
            if best is None or c<best[0]: best=(c,f,N); sv(S0+'b'); sb=sst()
            break
    if best is None: raise Exception('no plan '+nm)
    ld(S0+'b'); rst(sb); it='A' if kind=='A' else 'B'; stp(it); CD.t=tk(); stp(it); FW.f=best[1]
    print(nm,'thrown',CD.t,P()[:2],'facing',best[1:],[(b,a,p[0],p[2]) for b,a,p,_,_ in pk()],flush=True)
def svp(n): sv(n); pickle.dump((sst(),FW.y,FW.f),open('/tmp/w/%s.fw'%n,'wb'))
def ldp(n): ld(n); s,FW.y,FW.f=pickle.load(open('/tmp/w/%s.fw'%n,'rb')); rst(s)
def fwd():
    "measure forward yaw here: rail direction"
    i=info(); return FW.y
def fin6(src,T0,Y,PT,N=12,idle=0,Ts=(-4,-2,0,2,4),out='phr.p',s='k',hint=1,save=None):
    ldp(src); sq=seqN(0,N); dop(sq[:-1]); run(idle); dop(sq[-1:],hint); print('Z',tk(),P()); sv(s+'3')
    zaim(Y,PT,T0-6-tk(),pr=0); sv(s+'4'); shots(s+'4',[T0+t for t in Ts],Y,PT,out)
def valrow(nm,lim=300):
    "wait cheaply until the front one is at 80 in its bite; print a row for val.py"
    for i in range(lim):
        q=pk()
        if q[0][1]=='799e0' and q[0][4]>=80: break
        stp('C_Left' if i%2 else 'C_Right')
    else: print(nm,'no eat',q); return
    f=lambda a,t: t/122 if a in('799e0','78c40','79310') else .1
    print('VAL '+json.dumps(dict(nm=nm,T=tk(),m=P()[0],c=P()[1],q=[[p[0],p[2],y,f(a,t)] for b,a,p,y,t in q],an=[(a,t) for b,a,p,y,t in q])),flush=True)
def f2(src,nm,x,z,Tm=(46,74)):
    ldp(src)
    try: act('F2','A',x,z,CD.t+Tm[0],CD.t+Tm[1],rs=(x,z),rtol=10,lam=.05,fs=(3,)); svp(nm)
    except Exception as ex: print(nm,ex); return
    valrow(nm)
def s1(nm,ax,az):
    ldp('q1'); b=CD.t
    act('P1a','A',ax,az,b+82,b+104,rs=(ax,az+7),rtol=14,fs=(3,))
    act('P3a','A',2510,2695,b+110,b+162,rs=(2508,2700),rtol=14,fs=(0,))
    act('P2a','A',2770,3195,b+150,b+222,rs=(2775,3195),rtol=25,fs=(0,)); svp(nm+'4')
def s2(nm):
    ldp(nm+'4'); act('ball','ball',1,20,3400,3478,rtol=14,lam=.03,tries=2,fs=(3,)); svp(nm+'5')
    act('P2b','A',2460,3000,CD.t+46,CD.t+78,rs=(2460,2997),rtol=22,lam=.03,fs=(0,)); svp(nm+'6'); print(items())
def s3(nm,F1,P3,out=''):
    ldp(nm+'6'); h=CD.t
    act('F1','A',*F1,h+130,h+168,rs=F1,rtol=14,lam=.03,fs=(0,),tries=2)
    act('P3c','A',*P3,CD.t+50,CD.t+80,rs=P3,rtol=10,lam=.03,fs=(0,),tries=2); svp(nm+out+'7'); print(items())
    for i in range(90): stp('C_Left' if i%2 else 'C_Right')
    print(tk(),P()[:2],pk())
def s4(nm,A2,T=(3895,3960)):
    ldp(nm+'7'); act('A2','A',*A2,*T,rs=A2,rtol=18,lam=.02,fs=(0,),tries=3); svp(nm+'8')
def many(st3,Ts,YP,out):
    PH=0x800B0598; R={}
    for Y,Q in YP:
        for T in Ts:
            try:
                ld(st3); zaim(Y,Q,T-tk(),pr=0); a=[round(x,4) for x in view()]; stp('Z A'); stp('Z A')
                for i in range(4): stp('Z')
                R[(st3,T,Y,Q)]=(a,P()[0],e.rd(PH,0x3a0),[x for x in e.log])
            except AssertionError: raise
    pickle.dump(R,open('/tmp/w/'+out,'wb'))
def vary(src,idles,YP,out,Ts=None,T0=None,N=12):
    R={}
    for k in idles:
        ldp(src); sq=seqN(0,N); dop(sq[:-1]); run(k); dop(sq[-1:],1); n='%s_%d'%(src,k); sv(n)
        many(n,Ts,YP,'tmp_%s.p'%tag); R.update(pickle.load(open('/tmp/w/tmp_%s.p'%tag,'rb')))
    pickle.dump(R,open('/tmp/w/'+out,'wb'))
def s3b(o,F1,P3,A2=None,src='q6',rt=10):
    ldp(src); act('F1','A',*F1,3640,3684,rs=F1,rtol=14,lam=.03,fs=(0,),tries=2)
    act('P3c','A',*P3,CD.t+46,CD.t+80,rs=(P3[0],P3[1]-8),rtol=rt,lam=.03,fs=(0,),tries=2); svp(o+'7')
    for i in range(110): stp('C_Left' if i%2 else 'C_Right')
    print('##',o,tk(),P()[:2],pk())
def a2f2(src,nm,A2,F2,rt=18,T=(3915,3965),rt2=10):
    ldp(src+'7')
    try: act('A2','A',*A2,*T,rs=A2,rtol=rt,lam=.02,fs=(0,),tries=3)
    except Exception as ex: print(nm,ex); return
    svp(nm+'8'); f2(nm+'8',nm+'9',*F2); print(nm,items())
def fin7(src,T0,Y,PT,k=12,lead=34,N=12,Ts=(-2,0,2,4),out='phr.p',s='k',pr=0):
    "turns, idle in back view, turn right with stick ready, pan k ticks without zoom, then zoom"
    ldp(src); sq=seqN(0,N); dop(sq[:-1]); idle=T0-lead-16-tk(); run(max(0,idle)); dop(sq[-1:],1); print('pan',tk(),P(),'idle',idle)
    for j in range(k): stp('',-78,0)
    sv(s+'3'); print('Z',tk(),P()); zaim(Y,PT,T0-6-tk(),pr=pr); sv(s+'4'); shots(s+'4',[T0+t for t in Ts],Y,PT,out)
