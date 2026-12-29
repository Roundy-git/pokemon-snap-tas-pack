import json,contextlib,io
from bot import *
import s1
cfg=dict(ap=[-1870,275,690],tlook=1,first=30,back=1.0,mx=33,my=25,end=420,fire=8,x0=-2138,x1=-2050)
CLf,CRt=0x0200,0x0100
cfg.update(json.loads(sys.argv[1])); tag=cfg['tag']
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=T2(e)
st=dict(last=-99,log=[],prev=None,ap=0,fl=-99,h=0,hist=[],zoom=0,shots=[],n0=0,phase='knock',mode='')
N={0x801949a0:'idle',0x801906a0:'walk',0x80191ae0:'run',0x80192c20:'greet',0x80198bf0:'hitA',0x8019c270:'hitP',0x80195a70:'down',0x80197a00:'getup',0x8019a950:'eat',0x80196070:'DANCE'}
def turn(v,ey,lim=1.0):
    if e.f-st.get('ct',-9)<9: return v&~0xffff0000
    if abs(ey)>lim: st['ct']=e.f; return (CLf if ey>0 else CRt)
    return v
def back(S,Ew):
    h=st['hist']
    if len(h)>4 and math.dist(h[-1],h[-4])>2: st['h']=math.atan2(h[-1][0]-h[-4][0],h[-1][2]-h[-4][2])
    v,ey,ep=b.track(S,wrap(st['h']+math.pi*cfg['back']),.0); return turn(v,ey)
def cb(e):
    if e.f==5: e.load(cfg.get('start','beach4.st'))
    if e.f<14: return
    S=snap(e); by={hex(q['obj'])[-5:]:q for q in S['p']}; ma=by.get('28d80'); mb=by.get('2a910'); m2=by.get('04830')
    if not mb or not m2: return
    off=(0,0,0) if m2['P'][0]<1000 else (3000,0,-2000)
    w=lambda P:[P[0]-off[0],P[1],P[2]-off[2]]; E=S['eye']; Ew=w(E); P=w(mb['P']); st['hist'].append(Ew)
    an='hidden' if mb['flags'] else N.get(mb['ud'][32],hex(mb['ud'][32])); v=0; T=None
    inwin=cfg['x0']<=Ew[0]<=cfg['x1'] and Ew[2]<900
    if an=='hidden':
        if st['last']>0 and 'kf' not in st: st['kf']=st['last']
        hit=ma is None or N.get(ma['ud'][32]) in('hitP',)
        if not hit and e.f<cfg.get('pre',0): v=back(S,Ew)
        elif not hit:
            Q=ma['P']; r=b.solve(S,(Q[0],Q[1]+cfg.get('dy',40),Q[2]))
            if r:
                v,ey,ep=b.track(S,r[0],r[1]+.03)
                if e.f>=cfg['first'] and e.f-st['last']>24 and abs(ey)<.035 and abs(ep)<.03: v|=B; st['last']=e.f; print('PESTER',e.f,'d',round(math.dist(Q,E)))
        elif e.f>st['last']+cfg.get('D',0): v=back(S,Ew)
    elif an!='DANCE' and not st['ap']:
        t_left=(55-mb['t'])/.56 if an=='getup' else (0 if an in('greet','idle','walk') else 99)
        A3=cfg['ap']; T=[A3[0]+off[0],A3[1],A3[2]+off[2]]
        fly=math.hypot(T[0]-E[0],T[2]-E[2])/42+cfg.get('lag',4)
        if t_left<fly+cfg.get('lead',45):
            r=b.solve(S,T)
            if r:
                v,ey,ep=b.track(S,*r); v=turn(v,ey)
                if t_left<fly and abs(ey)<.05 and abs(ep)<.05: v|=A; st['ap']=e.f; print('APPLE',e.f,an,round(mb['t'],1))
        elif e.f>st['last']+cfg.get('D',0): v=back(S,Ew)
    else:
        near=math.hypot(P[0]+1886,P[2]-742)<cfg.get('near',45)
        if an in('idle','walk','greet','run') and not st['zoom'] and st['ap'] and (near or e.f-st['ap']>100) and e.f-st['fl']>40: v|=CD; st['fl']=e.f; print('FLUTE',e.f,an,'cart',[round(x) for x in Ew])
        if st['ap'] and (e.f>=cfg.get('hold',0) or st['zoom']) and an in('DANCE','eat','run','walk','idle'):
            C=(P[0],P[1]+cfg.get('lift',66),P[2]) if an in('DANCE','eat') else tuple(cfg.get('stop',[-1886,309,742])); at,_=s1.aim_px(Ew,C,cfg['mx'],cfg['my']); d=[at[i]-Ew[i] for i in range(3)]; yaw=math.atan2(d[0],d[2]); pit=math.asin(d[1]/20)
            cy,cp=b.view(S); ey=wrap(yaw-cy); ep=pit-cp
            cl=lambda q:int(max(-80,min(80,q))); gx=cfg.get('g',220)
            rt=wrap(ey-st.get('pe',ey)); st['pe']=ey; rt=0 if abs(rt)>.3 else rt; q=ey+rt*(cfg.get('ld',5) if not st['zoom'] else 2)
            gz=cfg.get('gz',700) if st['zoom'] else gx; st['ix']=max(-60,min(60,st.get('ix',0)+ey*(90 if st['zoom'] else 0)))
            sx=cl(-q*gz-st['ix']); st['iy']=max(-45,min(45,st.get('iy',0)+ep*60)) if abs(ep)<.15 else 0; sy=cl(-ep*gz-st['iy'])
            sx=int(math.copysign(9,sx)) if 3<=abs(sx)<9 else sx; sy=int(math.copysign(9,sy)) if 3<=abs(sy)<9 else sy
            if st['zoom']: v|=((sx&255)<<16)|((sy&255)<<24)
            else:
                v2,ey,ep=b.track(S,yaw,pit); v|=turn(v2,ey); rt=0
            print('  aim',e.f,round(ey,3),round(ep,3),st['zoom'],sx,sy,'dir',e.w(0x80382BFC)) if e.f%3==0 else None
            if (an=='DANCE' and abs(ey)<cfg.get('zin',.05) and abs(rt)<.03) or st['zoom']: v|=Z; st['zoom']+=1; st['iy']=0 if st['zoom']<4 else st['iy']; st['ix']=0 if st['zoom']<4 else st['ix']
            if an=='DANCE' and st['zoom']>12 and inwin and e.f%cfg['fire']<1 and abs(ey)<.045 and abs(ep)<.03: v|=A; st['shots'].append((e.f,round(ey,3),round(ep,3)))
        else: v|=back(S,Ew)
    if e.f==cfg.get('savef',-1): e.save('pre.st')
    if cfg.get('savef') and e.f==cfg['savef']+45: import shutil; shutil.copy(e.R+'state/pre.st',e.R+'state/pre_ok.st'); e.stop()
    if cfg.get('rec') and e.f<=cfg['recto']: e.rec(cfg['rec'])
    if cfg.get('rec') and e.f==cfg['recto']+1: e.recend(); e.stop(); return
    e.btn.value=v
    if an!=st['prev'] or e.f%40==0: print(e.f,round(S['T']),'cart',[round(x) for x in Ew],'M',[round(x) for x in P],an,'M2t',round(m2['t'],1),'photos',e.w(0x800AE278) if 0 else '',flush=True)
    st['prev']=an
    if e.f in cfg.get('shotf',[]): e.shot(f'/tmp/w/g{tag}_{e.f:05d}.png')
    if e.f>cfg['end'] or (Ew[0]>-2030 and Ew[2]<700):
        out=[]
        for i in range(60):
            p=e.rd(0x800B0598+i*0x3a0,0x3a0)
            if p[0]>>1==0 and struct.unpack('>f',p[4:8])[0]>1000 and struct.unpack('>I',p[0x20:0x24])[0]>>19==52: out.append(p)
        pickle.dump(dict(cfg=cfg,photos=out,shots=st['shots']),open(f'/tmp/w/b6_{tag}.p','wb')); print('photos saved',len(out),'press',st['shots'][:12]); e.stop()
e.run(cb)
