from ph import *
P1,P2,P3=0x6030,0x8d30,0xba30
# noisy run of a plan. plan: list of (kind,...) phases
def aimof(d):
    e=d.e; E=[e.rf(e.w(0x80382C30)+0x3c+4*i) for i in range(3)]; g=[e.rf(0x80382C1C+4*i)-E[i] for i in range(3)]; return math.atan2(g[0],g[2]),math.atan2(g[1],math.hypot(g[0],g[2]))
class H:
    """light stepping: only the aim is read each step"""
    def __init__(s,tag,secs=115): s.e=Biz(tag,secs=secs); s.e.step(); s.sx=s.sy=0.
    def load(s,n='S0',k=0): s.e.load(W_+n+'.State'); s.k=k; s.sx=s.sy=0.; s.ev=[]; s.last={}; s.inp=[]
    def step(s,b='',x=0,y=0): 
        x=int(x) if abs(x)>=6 else 0; y=int(y) if abs(y)>=6 else 0; s.e.step(b,x,y); s.inp.append((b,x,y)); s.k+=1
        if s.k>50:
            for q in s.run(): 
                if s.last.get(q[0])!=q[1]: s.ev.append((s.k,*q)); s.last[q[0]]=q[1]
    def run(s):
        e=s.e; out=[]
        for o in (P1,P2,P3):
            o|=0x80000000 if 0 else 0
            a=s.ad(o)
            if a is None: continue
            u=e.w(a+0x58); t=e.w(e.w(a+0x48)+0x4c); out.append((o,AN.get(e.w(u+0x80)&0xffff,0),round(e.rf(t+8)+s.O[0]),round(e.rf(t+16)+s.O[2])))
        return out
    def ad(s,o):
        e=s.e
        if not hasattr(s,'A') : s.A={}
        if s.k%8==0 or o not in s.A:
            s.O=off(e); s.A={}; x=e.w(0x8004A9F4); n=0
            while x and n<60: 
                n+=1
                if x&0xfffff in(P1,P2,P3) and e.w(x+0x58)>>24==0x80: s.A[x&0xfffff]=x
                x=e.w(x+4)
        return s.A.get(o)
    def to(s,yw,pt,b='',mx=60,gain=300,sl=10):
        a=aimof(s); dy=(yw-a[0]+math.pi)%(2*math.pi)-math.pi; dp=pt-a[1]; wx=max(-mx,min(mx,-dy*gain)); wy=max(-mx,min(mx,dp*gain))
        wx=0 if abs(dy)<.004 else math.copysign(max(17,abs(wx)),wx); wy=0 if abs(dp)<.004 else math.copysign(max(8,abs(wy)),wy)
        s.sx=wx if abs(wx)<=17 and abs(s.sx)<=17+sl else s.sx+max(-sl,min(sl,wx-s.sx)); s.sy=wy if abs(wy)<=12 and abs(s.sy)<=12+sl else s.sy+max(-sl,min(sl,wy-s.sy)); s.step(b,s.sx,s.sy)
    def snapd(s):
        class Z: pass
        z=Z(); z.k=s.k; z.c=cart(s.e); z.E=np.array(z.c['eye']); z.P=pokes(s.e); return snap(z)
BASE=dict(k1=7,y1=60,a2=(0,.075),k2=135,r2=136,left=2.0,back=182,a3=(1.163,-.2405),k3=230,r3=2,turn=244,a4=(.51,-.21),k4=278,aim=(.41,-.03),kz=296)
def run(h,p,nz,kend=330):
    """nz: t1,t2,t3,t4 steps; (dy,dp) aims a2,a3,a4; pit1"""
    g=lambda n: nz.get(n,0); h.load(); k1=p['k1']+g('t1'); k2=p['k2']+g('t2'); k3=p['k3']+g('t3'); k4=max(p['k4']+g('t4'),k3+47)
    while h.k<k1: h.step('',0,p['y1']+g('p1') if h.k<7 else 0)
    h.step('A'); h.step('A')
    if not p.get('simple'):
        for i in range(3): h.step('C_Right R')
        while h.k<52: h.step('R')
        for i in range(3): h.step('C_Left R')
        while h.k<100: h.step('R')
    by=.88
    y,q=p['a2']; 
    while h.k<k2:
        if h.k>50 and h.k%6==0 or h.k==100 or h.k>k2-4:
            u=[v for v in h.run() if v[0]==P2]; c=cart(h.e)['eye']; by=math.atan2(u[0][2]-c[0],u[0][3]-c[2]) if u else by
        h.to(by+p.get('o2',0)+g('y2'),q+g('q2'),'R' if h.k<p['r2']+g('r2') else '')
    h.step('A'); h.step('A'); y,q=p['a3']; am=[]
    while h.k<k3:
        if p.get('down'): h.to(p['left'] if h.k<p.get('lk',0) else y+g('y3')*5,-.2 if h.k<k3-22 else -.8,'',mx=75)
        elif h.k<p['back']: h.to(p['left'],q+.05,'',mx=78)
        else: h.to(y+g('y3'),q+g('q3'),'',mx=75)
    am.append(aimof(h)); h.sx=0; h.sy=-70 if p.get('down') else 0; h.step('A',0,h.sy); h.step('A',0,h.sy); h.sy=0
    for i in range(p['r3']): h.step('R')
    while h.k<p['turn']:
        if h.k<p.get('lk3',0): h.to(p['left'],-.3,'',mx=75)
        else: h.step('')
    y,q=p['a4']
    if not p.get('no4'):
        while h.k<k4: h.to(y+g('y4'),q+g('q4'),'')
        am.append(aimof(h)); h.sx*=.5; h.step('A',h.sx,h.sy*.5); h.step('A',h.sx,h.sy*.5)
    ya=p['aim'][0]
    while h.k<p['kz']:
        if p.get('vis') and h.k<=292 and h.k%3==0:
            u=[v for v in h.run() if v[0]==p.get('ref',P2)]; c=cart(h.e)['eye']
            if u: ya=math.atan2(u[0][2]-c[0],u[0][3]-c[2])+p['vis']
            if p.get('dbg') and h.k>288: print('held bearing',ya-p['vis'],h.k)
        h.to(ya+g('yA'),p['aim'][1]+g('qA'),'',mx=75,gain=420)
    S=[]
    if p.get('burst'):
        yb=ya-p['vis']; tA=g('tA'); m0=bytes(h.e.rd(0x800B0598,0x3a0*8)); h.sx=h.sy=0; k0=p['b0']+tA; T_=[]
        while h.k<p['b1']:
            j=h.k-k0; a=aimof(h); x=int(round(p['push']*(1+3*g('yA'))+0)) if h.k>=p['b0']+tA else 0; y=0
            h.step('Z A' if j>=0 and j%6<2 else 'Z',x,y); T_.append((h.k,a[0],a[1]))
        for i in range(12): h.step('Z',0,0)
        m=bytes(h.e.rd(0x800B0598,0x3a0*8)); recs=[m[i*0x3a0:(i+1)*0x3a0] for i in range(8) if m[i*0x3a0:(i+1)*0x3a0]!=m0[i*0x3a0:(i+1)*0x3a0]]
        return dict(inp=h.inp,ev=list(h.ev),am=am,nz=nz,recs=recs,T=T_)
    if p.get('kA'):
        h.sx=h.sy=0; kA=p['kA']+g('tA'); 
        while h.k<kA: h.step('Z',0,0)
        h.step('Z A',0,0); h.step('Z A',0,0)
        for i in range(6): h.step('Z',0,0)
        return dict(inp=h.inp,ev=list(h.ev),am=am,nz=nz,rec=bytes(h.e.rd(0x800B0598,0x3a0)))
    h.sx=h.sy=0
    while h.k<kend:
        h.step('Z',0,0)
        if h.k>=304 and (h.k%2==0 or h.k in(309,311,313)): S.append(h.snapd())
    return dict(inp=h.inp,ev=list(h.ev),S=S,am=am,nz=nz)
HB=dict(BASE,simple=1,r2=81,back=0,a3=(1.08,-.225),k3=230,r3=0,turn=236,k4=278,k2=137)
HC=dict(HB,no4=1,k2=149,a2=(0,.06),a3=(1.12,-.28),k3=236,y1=80,turn=242)
HD=dict(HC,k1=8,y1=62,k3=234,a3=(1.17,-.281),r2=80,kend=312,sym=1)
HE=dict(HD,k1=8,y1=63,k2=151,down=1,no4=0,k3=206,a3=(1.05,0),turn=250,a4=(.5,-.2),k4=277,kz=298,r2=73,kend=322)
HG=dict(HE,k1=8,y1=66,k2=130,a2=(0,.08),k3=206,a3=(1.0,0),turn=250,k4=275,r2=79,aim=(.56,-.025),kz=292,vis=-.10,burst=1,b0=302,b1=342,push=12)
HS=dict(HG,k2=151,a2=(0,.06),k3=206,a3=(1.05,0),k4=277,r2=73,ref=P1,vis=0.,push=-6,b0=300,b1=340)
HF=dict(HE,k1=8,y1=66,k2=131,a2=(0,.08),k3=206,a3=(1.0,0),turn=250,k4=275,r2=79,aim=(.535,-.03),kz=298,kA=314,vis=-.155)
def evs(r):
    f=lambda o,lo,hi,a=5:[v[0] for v in r['ev'] if v[1]==o and v[2]==a and lo<=v[0]<=hi]; return dict(p1=f(P1,200,330),p3=f(P3,200,330),p2=f(P2,50,330),hit=f(P2,60,330,3),rel=[v[0] for v in r['ev'] if v[1]==P2 and v[2]==2 and v[0]>70])
def noise(rng,st,sa): return dict(t1=int(round(st*rng.randn())),p1=int(8*sa/.012*rng.randn()),**{n:int(round(st*rng.randn())) for n in('t2','t3','t4','r2')},tA=int(round(st*rng.randn())),yA=1.1*sa*rng.randn(),qA=sa*rng.randn(),**{n:sa*rng.randn() for n in('y2','q2','y3','q3','y4','q4')})
if __name__=='__main__':
    tag,st,sa,seed,T=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); p=dict(dict(G=HG,S=HS)[sys.argv[7]] if len(sys.argv)>7 else HF); p.update(eval(sys.argv[6]) if len(sys.argv)>6 else {}); t0=time.time(); h=H('hm'+tag); rng=np.random.RandomState(seed); R=[]
    while time.time()-t0<T:
        nz={} if (st==0 and sa==0) else noise(rng,st,sa)
        try: r=run(h,p,nz,p.get('kend',330))
        except Exception as x: print('fail',repr(x)); h.close(); raise
        R.append(r); print(len(R),nz.get('t1'),nz.get('t2'),evs(r),['%.2f %.2f'%a for a in r['am']],flush=True)
        if st==0 and sa==0: break
    h.e.close(); pickle.dump((p,R),open('hm_%s.p'%tag,'wb')); print('%.0f s'%(time.time()-t0))
