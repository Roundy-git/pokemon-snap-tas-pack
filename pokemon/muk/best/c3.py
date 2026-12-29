from plan import *; from thr import items,view,fly; from traj import hit,aims
I2={0x801580f0:(0,0),0x801572a0:(1,0),0x8015ec20:(0,1),0x8015e650:(1,1)}; HITA=(0x8015a380,0x80160160)
D=((72,144,2),(60,300,5))
BOX={1:(500,2900,-1200,800),2:(650,2300,1100,1950),3:(-1000,60,2700,4000)}
class C3(Ctl):
    def __init__(c,tag,goals): c.mk={}; c.DS={}; c.DV={}; c.ref={}; c.pair=False; c.goals=goals; c.gc={}; c.hits={}; Ctl.__init__(c,tag,'/srv/bz/w/n200.State',{},16); c.st={}; c.ev=[]
    def gw(c,b):
        k=(b,c.mk.get(b,0),c.goals[b])
        if k not in c.gc: t=c.goals[b][:3]; yw=c.goals[b][3:] or None; c.gc[k]=GW(*t,BOX[b],300,189.,.01,60,yaw=yw) if k[1] else GW(*t,BOX[b],yaw=yw)
        return c.gc[k]
    def look(c):
        T=c.T(); A=pokes(c.e,(88,89,1,41)); c.P={q['beh']:q for q in A if q['id'] in (88,89) and 1<=q['beh']<=4}
        # a sample can fall in the middle of a game tick: objects already moved, counter not yet. two steady loops tell
        ah={}
        for nm,ob,rt,L in(('Z',[q for q in A if q['id']==41],2,32),('G',[c.P[4]] if 4 in c.P and c.P[4]['fl'] and 3 in c.P and not c.P[3]['fl'] else [],.5,72)):
            if ob:
                v=int(round(T-ob[0]['at']/rt))%L; s=c.ref.setdefault(nm,{}); s[v]=T
                for k in [k for k in s if T-s[k]>40]: del s[k]
                ah[nm]=1 if (v+1)%L in s else 0
        c.ah=ah; ahd={1:ah.get('Z',0),2:ah.get('G',0),3:ah.get('G',0)}; c.DP={q['o']:q for q in A if q['id']==1}
        if c.e.w(c.e.w(0x80366BAC))==1:
            for q in A: q['x']+=500; q['z']+=4000
        for o,q in c.DP.items():   # the four Dittos also draw random numbers: [kind, start tick, start pose, last anim time, loop]
            k={0x80120dd0:0,0x8011f0d0:1,0x80121f30:2,0x80124710:3}.get(q['anim'],0); s=c.DS.get(o); L=(120,80,320,50)[k]; rt=(1,1.25,1,1)[k]
            if s is None or k!=s[0] or (q['at']<s[3]-1 and not(k==1 and s[4]<4)): v=c.DV.get(o,q); c.DS[o]=[k,T-int(round(q['at']/rt)),(v['x'],v['z'],v['yaw']) if s else (q['x'],q['z'],q['yaw']),q['at'],0]
            else:
                if q['at']<s[3]-1: s[4]+=1
                s[3]=q['at']; s[1]=max(s[1],T-(64*s[4] if k==1 else 0)-int(round(q['at']/rt)))
        c.DV=c.DP
        for b,q in c.P.items():
            if q['fl']: continue
            s=c.st.get(b); kind,mk=I2.get(q['anim'],(2,None)); 
            if kind==2: kind=3 if q['anim'] in HITA else 2
            if mk is not None and c.mk.get(b)!=mk: c.mk[b]=mk; s=None if s and s[0]<2 else s
            if b in c.goals: c.w[b]=c.gw(b)
            if s is None: c.st[b]=[kind,1,T-round(q['at']*2)+1,q['x'],q['z'],q['yaw'],q['at']]; continue
            if kind!=s[0] or q['at']<s[6]-1:
                if kind==1 and s[0]==1 and s[1]<D[c.mk.get(b,0)][2]: s[1]+=1
                else:
                    o=c.pv.get(b,q); c.st[b]=[kind,1,T-round(q['at']*2)+1+ahd.get(b,0),o['x'],o['z'],o['yaw'],0]; c.ev.append((T,b,kind)); s=c.st[b]
            s[6]=q['at']
            if s[0]<2: s[2]=max(s[2],T+1-(s[1]-1)*(60 if c.mk.get(b,0) else 72)-int(round(q['at']*2)))
        c.pv=c.P
    def step(c,b='',x=0,y=0,raw=False):
        if c.pair and not raw:
            r=c.sn%16
            if r==0: c.btn={1:'C_Left',2:'C_Left',0:'C_Right',3:'C_Left'}.get(c.e.w(0x80382BFC),'C_Left')
            if r<2: b=(b+' '+c.btn).strip()
            c.sn+=1; raw=True
        Ctl.step(c,b,x,y,raw)
    def dur(c,b): return D[c.mk.get(b,0)]
    def next(c,b): s=c.st[b]; return s[2]+c.dur(b)[s[0]] if s[0]<2 else None
    def save(c,n): p='/srv/bz/w/%s_%s.State'%(c.tag,n); c.e.save(p); return pickle.dumps((p,c.inp,c.sn,c.st,c.ev,c.stall,c.mk,{k:list(v) for k,v in c.DS.items()}))
    def load(c,s): t=pickle.loads(s); p,c.inp,c.sn,c.st,c.ev,c.stall=t[:6]; c.mk=t[6] if len(t)>6 else {}; c.DS=t[7] if len(t)>7 else {}; c.e.load(p); c.pv={}; c.DV={}; c.look()
    def val(c,b): p=P3(c); t,q=p.cur(b); return t-c.T()+p.v(b,q)
class P3(Planner):
    def __init__(p,c,W=40,H=10,lam=3,wt=None,free=0): p.free=free; Planner.__init__(p,c,W,H,lam,wt)
    def sync(p):
        k=tuple(sorted((b,c) for b,c in p.c.mk.items()))+tuple(p.c.goals.items())
        if getattr(p,'k',None)!=k: p.k=k; p.cw={}; p.cv={}
    def cur(p,b):
        p.sync(); c=p.c; s=c.st[b]; q=c.pose(b); T=c.T(); I,S,_=c.dur(b)
        if s[0]==0: return s[2]+I,tuple(map(float,q))
        n=max(1,T-s[2]+1); best=None; st=(float(s[3]),float(s[4]),float(s[5]))
        for ch in range(3):
            k,v=c.w[b].walk(st,ch,min(n,S)); d=math.hypot(v[0]-q[0],v[1]-q[1])
            if best is None or d<best[0]: best=(d,ch)
        k,v=p.walk(b,st,best[1]); return s[2]+k+(I if k<S else 0),v
    def after(p,b,t,pose,o):
        I,S,_=p.c.dur(b)
        if o<0: return t+I,pose
        k,v=p.walk(b,pose,o); return t+k+(I if k<S else 0),v
    def turn(p,r):
        c=p.c
        for i in range(16): c.step('R' if r and i==0 else '')
        for i in range(p.free): c.step(raw=True)
    def score(p,ws):
        # value at goal: prefer to stay put
        return sum(p.wt.get(b,1)*((t+p.v(b,q)) if p.v(b,q)>0 else t*.2+(min(t,1e9)*.0)) for b,(t,q) in ws.items()) if False else sum(p.wt.get(b,1)*(t+p.v(b,q)) for b,(t,q) in ws.items())
def info(c,p=None): 
    return 'T %d p%.4f '%(c.T(),c.p())+' '.join('%d%s:%s(%.0f,%.0f,%.2f)%s'%(b,'GM'[c.mk.get(b,0)],'iweh'[c.st[b][0]],*c.pose(b),('V%.0f'%(p.v(b,p.cur(b)[1])) if p and b in c.goals and c.st[b][0]<2 else '')) for b in sorted(c.st) if b in c.P)
def dirn(c): return c.e.w(0x80382CC4 if 0 else 0,) if 0 else view(c.e)[1]
def turn_to(c,p,yaw,plan=True):
    """finish the current turn grid, stall on until the camera is at the stall direction nearest to yaw"""
    for _ in range(6):
        while c.sn%c.stall: c.step()
        if abs((view(c.e)[1]-yaw+math.pi)%(2*math.pi)-math.pi)<.8: return
        p.turn(p.plan()[0][0] if plan else 0)
    print('turn_to stuck',view(c.e)[1:],c.e.w(0x80382BFC),c.sn//16%2)
    raise SystemExit
def wview(c):
    E,y,t=view(c.e)
    if c.e.w(c.e.w(0x80366BAC))==1: E=[E[0]+500,E[1],E[2]+4000]
    return E,y,t
def shoot(c,p,b,maxn=60,R=105,btn='B',verbose=1,tip=0,x0=0,y0=0,imin=4,tmin=0):
    """from the end of a turn: pan (unzoomed) until a ball thrown now would reach walker b, then throw"""
    q=c.pose(b); E,yw,pt=wview(c); gy=c.P[b]['y']+90+(60 if c.mk.get(b) else 0)
    def tgt(T):
        s=c.st[b]
        if s[0]!=1: q=c.pose(b); return (q[0],gy,q[1])
        # position along its path at time T
        st=(float(s[3]),float(s[4]),float(s[5])); q=c.pose(b); t,v=p.cur(b); n=max(1,c.T()-s[2]+1); best=None
        for ch in range(3):
            k,v=c.w[b].walk(st,ch,min(n,c.dur(b)[1])); d=math.hypot(v[0]-q[0],v[1]-q[1])
            if best is None or d<best[0]: best=(d,ch)
        k,v=c.w[b].walk(st,best[1],int(max(1,min(T-s[2]+1,c.dur(b)[1])))); return (float(v[0]),gy,float(v[1]))
    x=x0; y=y0; res=(0,.05); pb=None; srx=lambda: (c.e.w(0x80382C14)+2**31)%2**32-2**31; sry=lambda: (c.e.w(0x80382C18)+2**31)%2**32-2**31
    mod=lambda:(-math.atan(srx()*.00434),-math.atan(sry()*.00434))
    for i in range(maxn):
        E,yw,pt=wview(c); m=mod(); off=(m[0]+res[0],m[1]+res[1]); vy=(E[1]-pb)/1 if pb else 0; pb=E[1]
        if i%4==0:
            tg=tgt(c.T()+120); yaw,a=aims(E,(0,vy,0),tg,R=60)
            if not a: print('no arc',c.T(),E,tg); return False
            dy=lambda th:abs(th-(pt+off[1])); th=min((abs(t-(pt+off[1])),t,f) for t,f in a); f=th[2]; th=th[1]
        ex=-((yaw-(yw+off[0])+math.pi)%(2*math.pi)-math.pi); ey=th-(pt+off[1])
        near=abs(ex)<.06 and abs(ey)<.07 and c.T()+2+f>=tmin
        if near or i==4:
            S=c.save('sh'); old={k[0] for k in items(c.e)}; c.step(btn,int(x),int(y),raw=True); c.step(btn,int(x),int(y),raw=True); it=None
            for _ in range(14):
                nw=[k for k in items(c.e) if k[0] not in old]
                if nw and any(nw[0][3]): it=nw[0]; break
                c.step('',raw=True)
            if it:
                tgf=tgt(c.T()+f); bp0=it[2] if c.e.w(c.e.w(0x80366BAC))==0 else [it[2][0]+500,it[2][1],it[2][2]+4000]; r=hit(bp0,it[3],tgf,R); d=it[3]; byw=math.atan2(d[0],d[2]); bp=math.atan2(d[1],math.hypot(d[0],d[2]))
                if verbose>1: print('   probe',i,'view %.2f %.2f'%(yw,pt),'ball %.2f %.2f'%(byw,bp),'want %.2f %.2f'%(yaw,th),'R',srx(),sry(),'res %.2f %.2f'%(byw-yw-m[0],bp-pt-m[1]),'hit',r[0],'miss %.0f'%r[1],[round(v) for v in r[2]],'E',[round(E[k]-it[2][k]) for k in range(3)])
                if r[0]<0 and c.T()-r[0]>=tmin-1:
                    if verbose: print('  throw at %d T%d p%.4f'%(b,c.T(),c.p()),'pan',i,'flight',-r[0],'miss %.0f'%r[1],flush=True)
                    return c.T()-r[0]
                res=((byw-yw-m[0]),(bp-pt-m[1]))
            c.load(S)
        gx=max(-78,min(78,ex*900+(12 if ex>.015 else -12 if ex<-.015 else 0))); gyy=max(-78,min(78,ey*900+(12 if ey>.015 else -12 if ey<-.015 else 0))); x+=max(-12,min(12,gx-x)); y+=max(-12,min(12,gyy-y))
        c.step('',int(x) if abs(x)>=7 else 0,int(y) if abs(y)>=7 else 0,raw=True)
    print('no throw',b); return False
def left_pair(c,p):
    """stall between yaw 1.57 and 3.14: both turns take exactly 16 steps there"""
    while c.sn%16: c.step()
    c.pair=True
    for i in range(3):
        if abs(view(c.e)[1]-1.571)<.1: break
        p.turn(0)
def photo(c,b,h=1085,n=80,verbose=1):
    """from the end of a turn: zoom, pan to walker b, take one photo as soon as it is in focus, zoom out"""
    x=y=0; wrap=lambda a:(a+math.pi)%(2*math.pi)-math.pi
    for i in range(n):
        E,yaw,pit=wview(c); q=c.P[b]; d=(q['x']-E[0],h-E[1],q['z']-E[2]); a=math.atan2(d[0],d[2]); t=math.atan2(d[1],math.hypot(d[0],d[2])); ex=-wrap(a-yaw)/.0003125/6; ey=(t-pit)/.0001875/6
        foc=c.e.w(0x803AE768)==1; who=c.e.w(0x803AE76C)
        if i>8 and foc and who==q['o']:
            c.step('Z A',int(x),int(y),raw=True); c.step('Z A',raw=True); 
            for k in range(8): c.step('Z',raw=True)
            for k in range(14): c.step('',raw=True)
            if verbose: print('  photo of',b,'T',c.T(),'p%.4f'%c.p(),'pan',i,'G3 hidden',c.P[3]['fl'],view(c.e)[1:],flush=True)
            return True
        gx=max(-66,min(66,ex)); gy=max(-66,min(66,ey)); x+=max(-12,min(12,gx-x)); y+=max(-12,min(12,gy-y)); X,Y=int(round(x)),int(round(y))
        c.step('Z',X if abs(X)>=7 else 0,Y if abs(Y)>=7 else 0,raw=True)
    print('no focus',ex,ey); return False
def recover(c):
    """after a pan the first turn is longer than 16 steps: turn back to the other stall direction with enough time"""
    c.sn=(c.sn+15)//16*16; b={0:'C_Right',1:'C_Left',2:'C_Left',3:'C_Left'}.get(c.e.w(0x80382BFC),'C_Left')
    for i in range(21): c.step(b if i<2 else '',raw=True)
def evolve(c,p,b,yaw,t0,lim,stop=None):
    """throw balls at b until it is a Muk"""
    n=0; tarr=0; th=0; c.arr=[]
    while time.time()-t0<lim:
        if c.mk.get(b) or c.st[b][0]==2 and c.ev[-1][0]>0 and c.P[b]['anim']==0x80159940: return n
        turn_to(c,p,yaw)
        s=c.st[b]; nh=sum(1 for t,bb,k in c.ev if bb==b and k==3)
        if c.T()<tarr-35 or (s[0]==3 and c.T()+90<s[2]+45): p.turn(p.plan()[0][0]); continue
        if th>=3 and c.T()<tarr+130 and sum(any(bb==b and k==3 and abs(t-a)<14 for t,bb,k in c.ev) for a in c.arr)>=3: p.turn(p.plan()[0][0]); continue
        S=c.save('ev'); r=shoot(c,p,b)
        if not r: c.load(S); p.turn(p.plan()[0][0]); p.turn(p.plan()[0][0]); n+=1; continue
        tarr=r; th+=1; c.arr.append(r); c.sn=(c.sn+15)//16*16; 
        # line the turn direction up again: at +90 the next turn must be to the right
        recover(c)
        while c.T()<r+4: p.turn(p.plan()[0][0])
        print('  hits so far',b,[t for t,bb,k in c.ev if bb==b and k==3],info(c,p),flush=True)
    return -1
