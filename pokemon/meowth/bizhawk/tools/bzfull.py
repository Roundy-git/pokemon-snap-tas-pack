# whole 4510 route with real inputs. args: seed seconds json
import json,random,copy
sys_=__import__('sys'); sys_.path[:0]=['/srv/bz','/tmp/w/emu']; from bot import *; from bzemu import Bz; import types
sd=int(sys.argv[1]); random.seed(sd); TL=float(sys.argv[2])
C=dict(rel=[297,0],pest=[90,0],pth=[.23,0],f1=[354,0],h1=[4,0],g1=[2,0],h2=[3,0],apw=[12,0],f3=[21,0],h3=[3,0],st=[3,0],yaw=[1.83,0],pit=[-.19,0],xf=[-2138,0],zd=[3,0],beat=[40,0],nf=2,n=1e9,out='full',snap=0,state='prespawn.st')
C.update(json.loads(sys.argv[3]) if len(sys.argv)>3 else {})
P0=pickle.load(open('/tmp/w/fw/x.p','rb'))['x']; PT=[(n,x-(3000 if x>-2000 else 0),z+(2000 if x>-2000 else 0)) for n,(x,z) in sorted(P0.items())]
def prog(E):
    i=min(range(len(PT)),key=lambda i:(PT[i][1]-E[0])**2+(PT[i][2]-E[2])**2); i=min(max(i,1),len(PT)-2); a,b=PT[i-1],PT[i+1]
    dx,dz=b[1]-a[1],b[2]-a[2]; return a[0]+(b[0]-a[0])*((E[0]-a[1])*dx+(E[2]-a[2])*dz)/(dx*dx+dz*dz)
N={0x801949a0:'idle',0x801906a0:'walk',0x80191ae0:'run',0x80192c20:'greet',0x80198bf0:'hitA',0x8019c270:'hitP',0x80195a70:'down',0x80197a00:'getup',0x8019a950:'eat',0x80196070:'DANCE'}
e=Bz(int(TL)+60,draw=True); e.btn=types.SimpleNamespace(value=0); e.f=10; e.stop=lambda:setattr(e,'done',1); e.done=0; e.view_log=[]; R=[]; st={}; t0=time.time(); CL,CR,RT=0x200,0x100,0x1000
G=lambda k:random.gauss(*C[k])
def Q():
    q={k:G(k) for k in C if isinstance(C[k],list)}
    for k,(a,z) in C.get('uni',{}).items(): q[k]=random.uniform(a,z)
    if C.get('f3sum'): q['f3']=max(3,C['f3sum']-q['apw'])
    return q
def new():
    global b
    e.btn.value=0
    if CK:
        st.clear(); st.update(copy.deepcopy(CK['st'])); st['q']={**CK['st']['q'],**Q()} if 0 else Q(); sched(); e.load(CK['f']); e.log[:]=CK['log']; b.ix=b.iy=0; return
    b=T2(e); st.clear(); st.update(k=0,q=Q(),n0=None,ev=[],press=[],seq=None,ap=None,an=None,fl=None,z=None,sh=None,pest=None,stop=None); e.btn.value=0; e.load(C['state']); e.log.clear()
SL=C.get('slew',12); GN=C.get('gain',.55)
def slew(v):
    sg=lambda q:q-256 if q>127 else q
    t=[sg(v>>16&255),sg(v>>24&255)]; p=st.setdefault('sp',[0,0])
    for i in(0,1):
        a=t[i] if st.get('raw') else max(-70,min(70,t[i]*GN)); d=a-p[i]
        if p[i]*a<0: a=0; d=-p[i]
        p[i]+=max(-SL,min(SL,d))
    o=[int(round(q)) for q in p]; o=[0 if abs(q)<3 else q for q in o]
    return (v&0xffff)|((o[0]&255)<<16)|((o[1]&255)<<24)
def sched():
    q=st['q']; del st['press'][st['np']:]; t=st['tb']+q['apw']; st['ap']=round(t); P(st['ap'],A,3); t+=q['f3']
    P(round(t),CR); t+=9+q['h3']; P(round(t),CL); t+=9; st['turn']=round(t+q['st'])
CK=pickle.load(open(C['use'],'rb')) if C.get('use') else {}
def P(k,b,d=2): st['press'].append((k,k+d,b))
def cb(e):
    st['k']+=1; k=st['k']
    if k<4: return
    S=snap(e); q=st['q']; ps=[p for p in S['p'] if p['id']==52 and p['P']]; m2=[p for p in ps if abs(p['P'][1]-323)<2 and p['P'][0]!=0]; v=0
    if not m2: vv,ey,ep=b.track(S,b.cur(S)[0],q['pth']); e.btn.value=slew(RT|(vv&0xff000000)); return
    off=(0,0,0) if m2[0]['P'][0]<1000 else (3000,0,-2000); w=lambda A:[A[0]-off[0],A[1],A[2]-off[2]]; E=w(S['eye']); pr=prog(E); xs=[(p,w(p['P'])) for p in ps]
    if st['n0'] is None: st['n0']=k
    led=[p for p,W in xs if abs(W[0]+2089)<8 and abs(W[2]-1313)<8 and W[1]>370]; m1=[(p,W) for p,W in xs if p is not m2[0] and p not in led and p['flags']==0 and -2100<W[0]<-1700 and W[1]<330 and W[2]>600]
    if C.get('ck') and not CK and k-st['n0']==C['ck']: CK.update(f=f'/srv/bz/w/ck_{C["out"]}.State',log=list(e.log),st=copy.deepcopy(st)); CK['st']['k']-=1; e.save(CK['f']); pickle.dump(CK,open(CK['f']+'.p','wb'))
    if pr<q['rel']: v|=RT
    lf=N.get(led[0]['ud'][32],hex(led[0]['ud'][32])) if led else None
    if lf!=st.get('lf'): st['lf']=lf; st.setdefault('le',[]).append((k-st['n0'],round(pr),lf))
    if C.get('early') and pr>330 and not m1: k=9999
    if st.get('hit') is None and led and N.get(led[0]['ud'][32])=='hitP': st['hit']=(k-st['n0'],round(pr))
    if st['pest'] is None:
        vv,ey,ep=b.track(S,b.cur(S)[0],q['pth']); v|=vv&0xff000000
        if pr>=q['pest']: v|=B; st['pest']=(k,round(pr),round(b.cur(S)[1],3))
    elif st['seq'] is None:
        if k-st['pest'][0]<110 and k-st['pest'][0]>4:
            cy,cp=b.view(S); sy=int(max(-80,min(80,(cp-0.0)*200))) if abs(cp)>.02 else 0; v|=(sy&255)<<24 if abs(sy)>=8 else 0
        if pr>=q['f1']:
            t=k; st['seq']=1
            for h,g in((q['h1'],q['g1']),(q['h2'],0))[:C['nf']]: P(round(t),CR); t+=9+h; P(round(t),CL); t+=9+g
            st['tb']=t; st['np']=len(st['press']); sched()
        if 0:
            t+=q['apw']; st['ap']=round(t); P(st['ap'],A,3); t+=q['f3']
            if C.get('f3on',1): P(round(t),CR); t+=9+q['h3']; P(round(t),CL); t+=9
            st['turn']=round(t+q['st'])
    if st['seq']:
        for a,z_,bt in st['press']:
            if a<=k<z_: v|=bt
        M=m1[0] if m1 else None; an=N.get(M[0]['ud'][32],hex(M[0]['ud'][32])) if M else None
        if an!=st['an']: st['ev'].append((k-st['n0'],an,round(pr),round(E[0]),[round(x) for x in M[1]] if M else None)); st['an']=an
        if k>=st['turn'] and not st['z']:
            cy,cp=b.cur(S); ey=(q['yaw']-cy+math.pi)%(2*math.pi)-math.pi; ep=q['pit']-cp
            if abs(ey)<.03: st['yd']=1
            if abs(ep)<.02: st['pd']=1
            m=lambda e,k,hi,lo:0 if e==0 else math.copysign(max(lo,min(hi,abs(e)*k)),-e)
            x=0 if st.get('yd') else m(ey,C.get('ky',260),75,14); y=0 if st.get('pd') else m(ep,C.get('kp',150),40,14)
            v|=((int(x)&255)<<16)|((int(y)&255)<<24); st['raw']=1
        if st['fl'] is None and E[0]>=q['xf'] and M: v|=CD; st['fl']=(k,round(E[0]),an,[round(x) for x in M[1]])
        if st['fl'] and k==st['fl'][0]+1: v|=CD
        if st['fl'] and k>=st['fl'][0]+q['zd']: st['z']=1; v|=Z
        if st['z']: v&=0xffff
        if st['z'] and an=='DANCE' and st['sh'] is None and (M[0]['t']%150)>=q['beat']-1 and k>st['fl'][0]+q['zd']+7: 
            v|=A; st['sh']=(k-st['n0'],round(M[0]['t']%150,1),round(E[0],1),round(m2[0]['t']%50,1),[round(x) for x in M[1]],round(b.view(S)[0],3),round(b.view(S)[1],3))
        if st['sh'] and k==st['sh'][0]+st['n0']+1: v|=A
    if st['seq'] and k>=st['turn'] and not st['z']: st.setdefault('tr',[]).append((k-st['n0'],round(b.cur(S)[0],3),round(b.cur(S)[1],3),*[round(q) for q in st['sp']]))
    v=slew(v); e.btn.value=v
    if C['snap'] and (k-st['n0'])%C['snap']==0: e.shot(f'/srv/bz/w/fs/{k-st["n0"]:03d}.png'); print(k-st['n0'],'pr',round(pr),'x',round(E[0]),st['an'],'pit',round(b.view(S)[1],2))
    if (st['sh'] and k>st['sh'][0]+st['n0']+12) or E[0]>-2085 or k>800:
        k=min(k,800)
        ph=[]; r0=e.rd(0x800B0598,0x3a0); print('photo head',r0[:40].hex(),e.w(0x800AC0E0)); rawp=r0
        for i in range(8):
            p=e.rd(0x800B0598+i*0x3a0,0x3a0)
            if p[0]>>1==0 and struct.unpack('>f',p[4:8])[0]>10 and struct.unpack('>I',p[0x20:0x24])[0]>>19==52: ph.append(p)
        R.append(dict(tr=st.get('tr'),raw=rawp,log=list(e.log),fc=e.fc,q=dict(q),ev=st['ev'],fl=st['fl'],shots=[st['sh']] if st['sh'] else [],pest=st['pest'],ap=st['ap'] and st['ap']-st['n0'],ph=ph,hit=st.get('hit'),le=st.get('le'),ds=1 if any(x[1]=='DANCE' for x in st['ev']) else None))
        if time.time()-t0>TL or len(R)>=C['n']: pickle.dump(R,open(f'/tmp/w/{C["out"]}_{sd}.p','wb')); e.stop()
        else: new()
e.wait(); e.cmd('I 1' if not C['snap'] else 'I 0'); new()
try:
    while not e.done:
        if e.f>10: e.wait()
        e.f+=1; cb(e); e.done or e.go(e.btn.value)
except EOFError: print('eof')
e.close(); print(len(R),time.time()-t0)
if C['n']<5:
    for r in R: print(r['pest'],'hit',r['hit'],'apple',r['ap'],r['ev'],'flute',r['fl'],'shot',r['shots'],len(r['ph']))
