import sys,json
from bot import *; from rob import solid
from geo2 import g as gnd,launch,region,T as TR,BAD
a=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
tag=a.get('tag','s1'); os.makedirs(E+'run_'+tag+'/state',exist_ok=True)
import shutil; RS=a.get('resume')
shutil.copy(f'/tmp/w/{RS}.st' if RS else '/tmp/w/val.st',E+'run_'+tag+'/state/'+('r.st' if RS else 'val.st'))
e=Emu('/tmp/w/snap.z64',tag); b=T2(e)
NM={'3158':'A','d818':'B','1398':'C','ba58':'D','f5d8':'E'}
REF={NM[o]:[t[f] for f in sorted(t)] for o,t in TR.items()}   # every 2 frames from spawn
CD_=[]; SP=[]; st=dict(off=0,pz=None,seen={},hit={},last=-99,ev=[],cur=None); LOG=[]
order=a.get('order','ABCDE'); delay=a.get('delay',3); gap=a.get('gap',30); lookidle=a.get('idle',None)
KO=0
if RS:
    Z_=pickle.load(open(f'/tmp/w/{RS}.bs','rb')); st.update(Z_['st']); st['ev']=[]; b.ix,b.iy=Z_['ix']; KO=Z_['k']-8+1; LOG.extend(Z_['log'])
def cb(e):
    if e.f==4: e.load('r.st' if RS else 'val.st'); return
    if e.f<8: return
    k=e.f+KO; S=snap(e); E_=S['eye']
    if st['pz'] is not None and E_[2]+st['off']<st['pz']-1000: st['off']+=4000
    st['pz']=E_[2]+st['off']; off=st['off']; cp=e.rf(0x80366BA4+4) if 0 else 0
    P={}
    for q in S['p']:
        n=NM.get(hex(q['obj'])[-4:])
        if n and q['id']==7:
            P[n]=(q['P'][0],q['P'][1],q['P'][2]+off,q['flags'],q['ud'][32],struct.pack('>68I',*q['ud']))
            if q['flags']==0 and n not in st['seen']: st['seen'][n]=k
    LOG.append((k,(E_[0],E_[1],st['pz']),P,st['cur'],b.cur(S),items(e)))
    def pred(n,df):
        i=(k-st['seen'][n]+df)/2; R=REF[n]; j=int(i)
        if j+1>=len(R): return None
        u=i-j; return [R[j][c]*(1-u)+R[j+1][c]*u for c in range(3)]
    def swimming(n):
        if (n=='D' and k<a.get('dmin',0)) or n not in P or n not in st['seen'] or P[n][3]!=0: return False
        r=pred(n,0); return r is not None and math.dist(r[::2],(P[n][0],P[n][2]))<60
    cand=[]
    for n in order:
        if not swimming(n) or st['hit'].get(n,-99)>k-a.get('flight',75): continue
        d=12; ok=None
        for _ in range(6):
            t=pred(n,d+delay)
            if t is None: break
            tt=(t[0],t[1]+a.get('hy',25),t[2]-off); r=b.solve(S,tt)
            if r is None: break
            d=math.hypot(tt[0]-E_[0],tt[2]-E_[2])/(50*math.cos(r[1])); ok=r
        else:
            yaw=ok[0]; yw=math.atan2(t[0]-E_[0],t[2]-st['pz']); l=launch(t[0]-50*math.sin(yw),t[1],t[2]-50*math.cos(yw),yw); g=region(l)
            good=(solid(l,a.get('mar',{}).get(n,60))==('F' if n=='D' else 'L')); cand.append((n,ok,good,[round(l[0]),round(l[2])],g,round(d)))
    CD_.append((k,[(c[0],c[2],c[3]) for c in cand])); v=0; tg=next((c for c in cand if c[2]),None) or (cand[0] if cand else None)
    fo=next((f[2] for f in a.get('focus',[]) if f[0]<=k<f[1]),None)
    if fo and not (tg and tg[2]): tg=next((c for c in cand if c[0]==fo),tg)
    if tg:
        if st['cur']!=tg[0]: st['cur']=tg[0]
        v,ey,ep=b.track(S,*tg[1])
        same=st.get('ln')==tg[0] and abs(ey-st.get('ley',9))<a.get('stab',.025); st['ln']=tg[0]; st['ley']=ey
        if tg[2] and same and abs(ey)<a.get('tol',.035) and abs(ep)<.04 and k-st['last']>gap:
            st['last']=k; st['hit'][tg[0]]=k; st['bt']=k; st['ev'].append((k,'throw',tg[0],tg[3],tg[4],'flight',tg[5]))
    if any(x<=k<y for x,y in a.get('rights',[a.get('right',[0,0])])):
        h=st.get('hd',0.)
        v,_,_=b.track(S,wrap(h-a.get('ra',1.4)),.0)
    if len(LOG)>12 and math.dist(LOG[-1][1][::2],LOG[-10][1][::2])>3: st['hd']=math.atan2(LOG[-1][1][0]-LOG[-10][1][0],LOG[-1][1][2]-LOG[-10][1][2])
    if any(x<=k<y for x,y in a.get('dash',[])): v|=0x1000*0+0x10*0+a.get('rbit',0x1000)
    eg=any(c[0]=='E' and c[2] for c in cand)
    if 'autod' in a and a['autod'][0]<=k<a['autod'][1] and not eg and 'E' not in st['hit']: v|=0x1000
    for i,(k0,k1,x,z) in enumerate(a.get('lures',[])):
        if k0<=k<k1 and i not in st.setdefault('ld',{}):
            r=b.solve(S,(x,gnd(x/100,z/100)[0]*100,z-off))
            if r:
                v2,ey,ep=b.track(S,*r); G_=a.get('lg',330); cl=lambda q:int(max(-80,min(80,q))); v2=((cl(-ey*G_)&255)<<16)|((cl(-ep*G_)&255)<<24); v=v2|(v&0x1000)
                if a.get('dbg'): print('aim',k,round(ey,2),round(ep,2),[round(q) for q in E_],round(r[1],2),hex(v))
                if abs(ey)<a.get('lt',.07) and abs(ep)<.07: st['ld'][i]=k; st['la']=k; st['ev'].append((k,'apple',x,z))
            break
    if k-st['last']<4: v|=B
    elif k-st.get('la',-99)<3: v|=0x80
    e.btn.value=v
    if k==a.get('save'): e.save(tag+'.st'); pickle.dump(dict(st=st,ix=(b.ix,b.iy),k=k,log=LOG[-14:]),open(f'/tmp/w/{tag}.bs','wb'))
    lk=a.get('look')
    if lk and k>=lk:
        pts=[P[n] for n in 'ABCDE' if n in P]
        ya=[math.atan2(p[0]-E_[0],p[2]-st['pz']) for p in pts]; m=ya[0]; ds=[wrap(y-m) for y in ya]; c=m+(max(ds)+min(ds))/2
        pi=[math.atan2(p[1]+60-E_[1],math.hypot(p[0]-E_[0],p[2]-st['pz'])) for p in pts]; pc=(max(pi)+min(pi))/2
        cy,cpp=b.view(S); v,ey,ep=b.aim(S,c,pc,a.get('gn',170))
        if k>lk+a.get('zd',45): v|=Z
        SP.append((k,round(math.degrees(max(ds)-min(ds)),1),round(math.degrees(max(pi)-min(pi)),1),[round(math.dist(p[:3:2],(E_[0],st['pz']))) for p in pts],round(ey,2),round(ep,2)))
        for f in a.get('snapf',[]):
            if f<=k<f+4: v|=0x80
        e.btn.value=v
    if k in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{k:05d}.png')
    if k>=a.get('end',1000):
        for n in 'ABCDE': st['ev'].append((n,'final',[round(x) for x in P[n][:3]] if n in P else 'gone', hex(P[n][4]) if n in P else ''))
        pickle.dump(LOG,open(f'/tmp/w/{tag}.sq','wb')); e.stop()
e.run(cb); pickle.dump(CD_,open(f'/tmp/w/{tag}.cd','wb')); pickle.dump(SP,open(f'/tmp/w/{tag}.sp','wb')); print(*st['ev'],sep='\n')
