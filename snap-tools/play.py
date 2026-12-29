# real-input trials from just before the apple throw. args: seed seconds json(cfg ranges)
import json,random
from bot import *; import s1; from hm import ground
sd=int(sys.argv[1]); random.seed(sd); TL=float(sys.argv[2]); C=dict(hd=[9,12],ld=[380,420],r=[0,8],react=[2,8],hold=[60,110],mx=[30.5,1.5],my=[18,1.2],dt=[0,3],tg=[37,112],n=1e9)
C.update(json.loads(sys.argv[3]) if len(sys.argv)>3 else {}); out=C.get('out','play')
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); R=[]; st={}; t0=time.time(); GZ=C.get('gz',900); U=lambda k:random.uniform(*C[k])
N={0x801949a0:'idle',0x801906a0:'walk',0x80191ae0:'run',0x80192c20:'greet',0x80198bf0:'hitA',0x8019c270:'hitP',0x80195a70:'down',0x80197a00:'getup',0x8019a950:'eat',0x80196070:'DANCE'}
CLf,CRt=0x200,0x100
def new():
    global b; b=T2(e); h=math.radians(U('hd')); d=U('ld'); T=(-1921+d*math.sin(h),897-d*math.cos(h))
    st.clear(); st.update(k=0,hd=math.degrees(h),ld=d,T=T,r=U('r'),react=U('react'),hold=U('hold'),mx=random.gauss(*C['mx']),my=random.gauss(*C['my']),dt=random.gauss(*C['dt']),thr=None,fl=None,ds=None,stop=None,z=0,ix=0,iy=0,ct=-99,land=None,shots=[],ran=0,hist=[],h=0,fired=[]); e.btn.value=0; e.load(C.get('state','pre_ok.st'))
def turn(v,ey,k):
    if k-st['ct']<9: return v&0xffff
    if abs(ey)>1.0: st['ct']=k; return CLf if ey>0 else CRt
    return v
def back(S,Ew,k):
    h=st['hist']
    if len(h)>4 and math.dist(h[-1],h[-4])>2: st['h']=math.atan2(h[-1][0]-h[-4][0],h[-1][2]-h[-4][2])
    v,ey,ep=b.track(S,wrap(st['h']+math.pi),0.); return turn(v,ey,k)
def cb(e):
    if e.f==5: new(); return
    if e.f<6: return
    st['k']+=1; k=st['k']
    if k<5: return
    S=snap(e); by={hex(q['obj'])[-5:]:q for q in S['p']}; mb=by.get('2a910'); m2=by.get('04830')
    if not mb or not m2: return
    off=(0,0,0) if m2['P'][0]<1000 else (3000,0,-2000); w=lambda P:[P[0]-off[0],P[1],P[2]-off[2]]; E=w(S['eye']); P=w(mb['P']); an=N.get(mb['ud'][32],'?'); v=0; st['hist'].append(E)
    if an=='run': st['ran']+=1
    if st['ran'] and an!='run' and st['stop'] is None: st['stop']=(k,[round(x) for x in P],round(E[0]),an)
    if an=='DANCE' and st['ds'] is None: st['ds']=(k,round(E[0]),round(m2['t'],1),[round(x) for x in P])
    if st['thr'] is None:
        g=ground(*st['T']); T=[st['T'][0]+off[0],(g[0] if g else 310),st['T'][1]+off[2]]
        r=b.solve(S,(T[0]-(T[0]-S['eye'][0])*C.get('sh',.0),T[1],T[2]-(T[2]-S['eye'][2])*C.get('sh',.0)))
        if r:
            v,ey,ep=b.track(S,*r); v=turn(v,ey,k)
            if k>=28+st['r'] and abs(ey)<.03 and abs(ep)<.03 and k-st['ct']>=9: v|=A; st['thr']=(k,[round(x) for x in E],an,b.cur(S))
        else: v=back(S,E,k)
    elif an=='DANCE' or k>=st['hold']:
        if k>=st['hold'] or st['z']:
            Q=(P[0],P[1]+66,P[2]) if an=='DANCE' else (-1888,328,738); at,_=s1.aim_px(E,Q,st['mx'],st['my']); d=[at[i]-E[i] for i in range(3)]; yaw=math.atan2(d[0],d[2]); pit=math.asin(d[1]/20); dy=wrap(yaw-st.get('py',yaw)); st['py']=yaw; dy=dy if abs(dy)<.05 else 0
            cl=lambda q:int(max(-80,min(80,q)))
            if not st['z']:
                v2,ey,ep=b.track(S,yaw+dy*4,pit+C.get('po',.09)); v|=turn(v2,ey,k)
                if an=='DANCE' and abs(ey)<.06 and abs(ep)<.08: st['z']=1; v|=Z
            else:
                st['z']+=1; cy,cp=b.view(S); ey=wrap(yaw+dy*2-cy); ep=pit-cp
                if st['z']<4: st['ix']=st['iy']=0
                st['ix']=max(-60,min(60,st['ix']+ey*90)); st['iy']=max(-45,min(45,st['iy']+ep*60)); sx=cl(-ey*GZ-st['ix']); sy=cl(-ep*GZ-st['iy']); v|=Z|((sx&255)<<16)|((sy&255)<<24)
                t=mb['t']%150
                for tg in C['tg']:
                    if st['z']>5 and -1<=t-(tg+st['dt'])<6 and k-(st['fired'][-1] if st['fired'] else -99)>8 and -2128<E[0]<-2085: v|=A; st['fired'].append(k); st['shots'].append((k,round(t,1),round(E[0]),round(m2['t'],1),round(ey,3),round(ep,3)))
        else: v=back(S,E,k)
    else: v=back(S,E,k)
    if st['thr'] and st['stop'] and st['fl'] is None and k>=st['stop'][0]+st['react'] and not st['z'] and an!='DANCE': v|=CD; st['fl']=(k,round(E[0]),an)
    if st['thr'] and st['stop'] is None:
        it=[w(x) for x in items(e)]
        if it: st['land']=[round(x) for x in it[0]]
    e.btn.value=v
    if C.get('rec') and k>=5: e.rec(C['rec'])
    if C.get('snap'):
        if st['thr'] and k==st['thr'][0]: e.shot('/tmp/w/A1.png'); print('throw',st['thr'],'M',P,'cart',E,'cur',b.cur(S))
        if st['stop'] and k==st['stop'][0]+3: e.shot('/tmp/w/A2.png')
        if st['fired'] and k==st['fired'][0]: e.shot('/tmp/w/A3.png'); print('shot',st['shots'],P)
    if (C.get('rec') and st['fired'] and k>=st['fired'][-1]+C.get('tail',14)) or k>330 or E[0]>-2083 or an in('hitA',) or (an=='eat') or (st['thr'] is None and k>100):
        ph=[]
        for i in range(12):
            p=e.rd(0x800B0598+i*0x3a0,0x3a0)
            if p[0]>>1==0 and struct.unpack('>f',p[4:8])[0]>1000 and struct.unpack('>I',p[0x20:0x24])[0]>>19==52: ph.append(p)
        R.append({x:st[x] for x in('hd','ld','r','react','hold','mx','my','dt','thr','fl','ds','stop','land','shots')}|dict(end=an,ph=ph,k=k,ex=E[0]))
        if C.get('rec'): e.recend()
        if time.time()-t0>TL or len(R)>=C['n']: pickle.dump(R,open(f'/tmp/w/{out}_{sd}.p','wb')); e.stop()
        else: new()
e.run(cb); print(len(R),time.time()-t0)
