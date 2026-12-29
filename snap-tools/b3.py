from bot import *
import json
cfg=json.loads(sys.argv[1]); tag=cfg['tag']; AP=cfg['ap']; back=cfg.get('back',1)
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=T2(e); st=dict(i=0,last=-99,log=[],reach=0,flute=-99,prev=None)
NAMES={0x801949a0:'idle',0x801906a0:'walk',0x80191ae0:'run',0x80192c20:'greet',0x80198bf0:'hitA',0x8019c270:'hitP',0x80195a70:'down',0x80197a00:'getup',0x8019a950:'eat',0x80196070:'DANCE'}
# work in block3 frame
def shift(S,mb): return (-1921.3-mb0[0],0) if 0 else None
def cb(e):
    if e.f==5: e.load(cfg.get('start','mb_3.st'))
    if e.f<14: return
    S=snap(e); by={hex(q['obj'])[-5:]:q for q in S['p']}; mb=by.get('2a910'); m2=by.get('04830'); v=0
    if not mb: print('no MB',e.f); e.stop(); return
    E=S['eye']; off=(0,0,0) if m2 and m2['P'][0]<1000 else (3000,0,-2000)   # block2->block3 frame offset
    w=lambda P:[P[0]-off[0],P[1],P[2]-off[2]]
    P=w(mb['P']); an=NAMES.get(mb['ud'][32],hex(mb['ud'][32])); Ew=w(E)
    T=None
    if st['i']<len(AP):
        a=AP[st['i']]; T=[a[0]+off[0],a[1],a[2]+off[2]]
        ready=(st['i']==0 and (an=='greet' or an=='idle' or (an=='getup' and mb['t']>cfg.get('t0',45)))) or (st['i']>0 and an in('eat','idle','walk') )
        if st['i']>0 and an=='eat' and st['last']>st.get('eat0',-1) : ready=False if st['prev']=='eat' and st.get('thrown') else ready
        pre=ready or (st['i']==0 and an in('getup',)) or an in('run','eat')
        if pre:
            r=b.solve(S,T)
            if r:
                v,ey,ep=b.track(S,*r)
                if ready and e.f-st['last']>24 and abs(ey)<.03 and abs(ep)<.03 and not(an=='eat' and st.get('thrown')):
                    v|=A; print('THROW',st['i'],'f',e.f,'eye',[round(x) for x in Ew],'MB',[round(x) for x in P],an); st['last']=e.f; st['i']+=1; st['thrown']=an=='eat'
        else: T=None
    elif an!='DANCE' and an in('idle','walk','greet') and e.f-st['last']>30 and e.f-st['flute']>24: v|=CD; st['flute']=e.f; print('FLUTE',e.f)
    if an!='eat': st['thrown']=False
    if T is None:
        # idle look: backwards along the cart heading to slow down, else at MB
        if back and st['i']<len(AP):
            yaw=e.rf(0x80366BBC)+math.pi if 0 else None
            cy,cp=b.view(S)
            if len(st['log'])>4:
                L=st['log'][-4]['E']; h=math.atan2(Ew[0]-L[0],Ew[2]-L[2]) if math.dist(Ew,L)>2 else st.get('h',0); st['h']=h
                v,_,_=b.track(S,wrap(h+math.pi*.75),0)
        else: v2,_,_=b.track(S,math.atan2(P[0]-Ew[0],P[2]-Ew[2]),math.atan2(P[1]+50-Ew[1],math.hypot(P[0]-Ew[0],P[2]-Ew[2]))); v|=v2
    e.btn.value=v
    M2=w(m2['P']) if m2 else None
    st['log'].append(dict(f=e.f,T=S['T'],E=Ew,MB=P,an=an,mbt=mb['t'],mbY=mb['Y'],M2=M2,m2t=m2 and m2['t'],m2Y=m2 and m2['Y'],m2a=m2 and m2['ud'][32],stop=e.w(0x80382C64),p=S['p'] if off[0]==0 else None))
    if an!=st['prev'] or e.f%50==0: print(e.f,round(S['T']),'eye',[round(x) for x in Ew],'MB',[round(x) for x in P],an,'d',round(math.dist(P,Ew)),'M2',M2 and [round(x) for x in M2],'stop',e.w(0x80382C64),'apples',[w(i) and [round(z) for z in w(i)] for i in items(e)],flush=True)
    st['prev']=an
    if e.f%60==0: e.shot(f'/tmp/w/r{tag}_{e.f:05d}.png')
    if e.f>cfg.get('end',900) or Ew[0]>-250: pickle.dump(st['log'],open(f'/tmp/w/run_{tag}.p','wb')); e.stop()
e.run(cb)
