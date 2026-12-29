# whole 4510 route with real inputs. args: seed seconds json
import json,random
from bot import *; import s1
sd=int(sys.argv[1]); random.seed(sd); TL=float(sys.argv[2])
C=dict(rel=[297,0],pest=[90,0],pth=[.23,0],f1=[354,0],h1=[4,0],g1=[2,0],h2=[3,0],apw=[12,0],f3=[21,0],h3=[3,0],st=[3,0],yaw=[1.83,0],pit=[-.19,0],xf=[-2138,0],zd=[3,0],beat=[40,0],lk0=[180,0],lk1=[300,0],nf=2,n=1e9,out='full',snap=0,state='prespawn.st')
C.update(json.loads(sys.argv[3]) if len(sys.argv)>3 else {})
P0=pickle.load(open('/tmp/w/fw/x.p','rb'))['x']; PT=[(n,x-(3000 if x>-2000 else 0),z+(2000 if x>-2000 else 0)) for n,(x,z) in sorted(P0.items())]
def prog(E):
    i=min(range(len(PT)),key=lambda i:(PT[i][1]-E[0])**2+(PT[i][2]-E[2])**2); i=min(max(i,1),len(PT)-2); a,b=PT[i-1],PT[i+1]
    dx,dz=b[1]-a[1],b[2]-a[2]; return a[0]+(b[0]-a[0])*((E[0]-a[1])*dx+(E[2]-a[2])*dz)/(dx*dx+dz*dz)
N={0x801949a0:'idle',0x801906a0:'walk',0x80191ae0:'run',0x80192c20:'greet',0x80198bf0:'hitA',0x8019c270:'hitP',0x80195a70:'down',0x80197a00:'getup',0x8019a950:'eat',0x80196070:'DANCE'}
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); R=[]; st={}; t0=time.time(); CL,CR,RT=0x200,0x100,0x1000
G=lambda k:random.gauss(*C[k])
def Q():
    q={k:G(k) for k in C if isinstance(C[k],list) and k not in('hunt','dash','look','fl','ap2')}
    for k,(a,z) in C.get('uni',{}).items(): q[k]=random.uniform(a,z)
    if C.get('f3sum'): q['f3']=max(3,C['f3sum']-q['apw'])
    return q
def new():
    global b; b=T2(e); st.clear(); st.update(k=0,q=Q(),n0=None,ev=[],press=[],seq=None,ap=None,an=None,fl=None,z=None,sh=None,pest=None,stop=None); e.btn.value=0; e.load(C['state'])
def P(k,b,d=2): st['press'].append((k,k+d,b))
def ride(S,k):
    if not st.get('rd'): st['rd']=k; st['lg']=[]
    n=k-st['rd']; ps=[p for p in S['p'] if p['id']==52 and p['P'] and (p['P'][0] or p['P'][2])]; e.btn.value=0; Ey=S['eye']
    D=sorted((round(math.hypot(p['P'][0]-Ey[0],p['P'][2]-Ey[2])),[round(x) for x in p['P']],N.get(p['ud'][32],hex(p['ud'][32])),round(p['t']%150),p['flags']) for p in ps)
    m=[p for p in ps if p['P'][0]>-600 and p['P'][0]<1000]; an=N.get(m[0]['ud'][32],hex(m[0]['ud'][32])) if m else None
    if an!=st.get('a2') or (C.get('pv') and n%C['pv']==0):
        if m: P=m[0]['P']; print(n,'cart',[round(x) for x in Ey],'M2',an,[round(x) for x in P],'dist',round(math.dist(P,Ey)),'t',round(m[0]['t']%150))
        st['a2']=an
    if C.get('dash') and C['dash'][0]<=n<C['dash'][1]: e.btn.value|=RT
    if C.get('look') and n==C['look'][0]: st['lk']=C['look'][1]
    if C.get('hunt') and m and n>=C['hunt'][1]-25 and n<C['hunt'][2]:
        P=m[0]['P']; L=st.get('lp',P); st['lp']=P; dd=math.dist(P,Ey); ld=C.get('ld',.045)*dd; T=[P[i]+(P[i]-L[i])*ld for i in range(3)]
        yw=math.atan2(T[0]-Ey[0],T[2]-Ey[2]); pt=math.asin((T[1]+C.get('hy',60)-Ey[1])/dd)+C.get('up',.0004)*dd; vv,ey,ep=b.track(S,yw,pt); e.btn.value|=vv
        if n>=C['hunt'][1] and (n-C['hunt'][1])%C['hunt'][3]<2: e.btn.value|=B if C['hunt'][0]=='B' else A
    if C.get('all') and n%C['all']==0: print('A',n,[round(x) for x in Ey],[round(x,2) for x in b.view(S)],*[(q_[0],q_[1],q_[2],q_[4]) for q_ in D])
    if C.get('vb') and n%12==0: print(n,[round(x) for x in Ey],[round(x,2) for x in b.view(S)],*D)
    for f in C.get('fl',[]):
        if f<=n<f+3: e.btn.value=CD
    for f in C.get('ap2',[]):
        if f<=n<f+3: e.btn.value=A
    if C.get('rs') and n%C['rs']==0 and n: e.shot(f"/tmp/w/fs/{C['out']}_{n:04d}.png")
    if n>C.get('rl',500): e.stop()
def cb(e):
    if e.f==5: new(); return
    if e.f<6: return
    st['k']+=1; k=st['k']
    if k<4: return
    S=snap(e)
    if C.get('ride') and (st.get('rd') or (st.get('E') and st['E'][0]>C['ride'])): return ride(S,k)
    q=st['q']; ps=[p for p in S['p'] if p['id']==52 and p['P']]; m2=[p for p in ps if abs(p['P'][1]-323)<2 and p['P'][0]!=0]; v=0
    RR=0 if C.get('nor') else RT
    if not m2: vv,ey,ep=b.track(S,b.cur(S)[0],q['pth']); e.btn.value=RR|(0 if C.get('nos') else vv&0xff000000); return
    off=(0,0,0) if m2[0]['P'][0]<1000 else (3000,0,-2000); w=lambda A:[A[0]-off[0],A[1],A[2]-off[2]]; E=w(S['eye']); pr=prog(E); st['E']=E; xs=[(p,w(p['P'])) for p in ps]
    if st['n0'] is None: st['n0']=k
    led=[p for p,W in xs if abs(W[0]+2089)<8 and abs(W[2]-1313)<8 and W[1]>370]; m1=[(p,W) for p,W in xs if p is not m2[0] and p not in led and p['flags']==0 and -2100<W[0]<-1700 and W[1]<330 and W[2]>600]
    if pr<q['rel']: v|=RR
    lf=N.get(led[0]['ud'][32],hex(led[0]['ud'][32])) if led else None
    if lf!=st.get('lf'): st['lf']=lf; st.setdefault('le',[]).append((k-st['n0'],round(pr),lf))
    if C.get('early') and pr>330 and not m1: k=9999
    if st.get('hit') is None and led and N.get(led[0]['ud'][32])=='hitP': st['hit']=(k-st['n0'],round(pr))
    if st['pest'] is None:
        vv,ey,ep=b.track(S,b.cur(S)[0],q['pth']); v|=0 if C.get('nos') else vv&0xff000000
        if pr>=q['pest']: v|=B; st['pest']=(k,round(pr),round(b.cur(S)[1],3))
    elif st['seq'] is None:
        if k-st['pest'][0]<110 and k-st['pest'][0]>4 and not C.get('noret'):
            cy,cp=b.view(S); sy=int(max(-80,min(80,(cp-0.0)*200))) if abs(cp)>.02 else 0; v|=(sy&255)<<24 if abs(sy)>=8 else 0
        if pr>=q['f1']:
            t=k; st['seq']=1
            if C.get('one'): P(round(t),CL); t+=9
            for h,g in((q['h1'],q['g1']),(q['h2'],2 if C['nf']>2 else 0),(q['h2'],0))[:C['nf']]: P(round(t),CR); t+=9+h; P(round(t),CL); t+=9+g
            t+=q['apw']; st['ap']=round(t); P(st['ap'],A,3); t+=q['f3']
            if C.get('f3on',1): P(round(t),CR); t+=9+q['h3']; (C.get('one') or P(round(t),CL)); t+=0 if C.get('one') else 9
            st['turn']=round(t+q['st'])
    if C.get('zc') and st['pest'] and 12<=k-st['pest'][0]<12+C['zc'] and not st['seq']: v|=Z
    if C.get('dn') and st['pest'] and 8<k-st['pest'][0]<8+C['dn'] and not st['seq']: v=(v&0xffffff)|((-80&255)<<24)
    if C.get('lk') and st['pest'] and not st['seq']:
        if not st.get('l0') and pr>=q['lk0']: st['l0']=k
        if st.get('l0') and not st.get('l1') and pr>=q['lk1'] and k>st['l0']+9: st['l1']=k
        if st.get('l0') and k<st['l0']+2: v=CR
        if st.get('l1') and k<st['l1']+2: v=CL
    if C.get('log') and (k-st['n0'])%C['log']==0: print(k-st['n0'],round(pr,1),[round(x,3) for x in b.view(S)],[round(x,3) for x in b.cur(S)],[round(x,1) for x in E],'ap' if st['ap'] and abs(k-st['ap'])<2 else '')
    if st['seq']:
        for a,z_,bt in st['press']:
            if a<=k<z_: v|=bt
        M=m1[0] if m1 else None; an=N.get(M[0]['ud'][32],hex(M[0]['ud'][32])) if M else None
        if an!=st['an']: st['ev'].append((k-st['n0'],an,round(pr),round(E[0]),[round(x) for x in M[1]] if M else None)); st['an']=an
        if k>=st['turn'] and not st['z']:
            vv,ey,ep=b.track(S,q['yaw'],q['pit']); 
            if abs(ey)<.012: vv&=~(0xff<<16)
            if abs(ep)<.012: vv&=~(0xff<<24)
            v|=vv
        if st['fl'] is None and E[0]>=q['xf'] and M: v|=CD; st['fl']=(k,round(E[0]),an,[round(x) for x in M[1]])
        if st['fl'] and k==st['fl'][0]+1: v|=CD
        if st['fl'] and k>=st['fl'][0]+q['zd']: st['z']=1; v|=Z
        if st['z']: v&=0xffff
        if st['z'] and an=='DANCE' and st['sh'] is None and (M[0]['t']%150)>=q['beat']-1 and k>st['fl'][0]+q['zd']+7: 
            v|=A; st['sh']=(k-st['n0'],round(M[0]['t']%150,1),round(E[0],1),round(m2[0]['t']%50,1),[round(x) for x in M[1]],round(b.view(S)[0],3),round(b.view(S)[1],3))
        if st['sh'] and k==st['sh'][0]+st['n0']+1: v|=A
    e.btn.value=v
    if C['snap'] and (k-st['n0'])%C['snap']==0: e.shot(f'/tmp/w/fs/{k-st["n0"]:03d}.png'); print(k-st['n0'],'pr',round(pr),'x',round(E[0]),st['an'],'pit',round(b.view(S)[1],2))
    if (st['sh'] and k>st['sh'][0]+st['n0']+12) or E[0]>-2085 or k>1300:
        k=min(k,1300)
        ph=[]
        for i in range(8):
            p=e.rd(0x800B0598+i*0x3a0,0x3a0)
            if p[0]>>1==0 and struct.unpack('>f',p[4:8])[0]>1000 and struct.unpack('>I',p[0x20:0x24])[0]>>19==52: ph.append(p)
        R.append(dict(q=dict(q),ev=st['ev'],fl=st['fl'],shots=[st['sh']] if st['sh'] else [],pest=st['pest'],ap=st['ap'] and st['ap']-st['n0'],ph=ph,hit=st.get('hit'),le=st.get('le'),ds=1 if any(x[1]=='DANCE' for x in st['ev']) else None))
        if time.time()-t0>TL or len(R)>=C['n']: pickle.dump(R,open(f'/tmp/w/{C["out"]}_{sd}.p','wb')); e.stop()
        else: new()
e.run(cb); print(len(R),time.time()-t0)
if C['n']<5:
    for r in R: print(r['pest'],'hit',r['hit'],'apple',r['ap'],r['ev'],'flute',r['fl'],'shot',r['shots'],len(r['ph']))
