# lure bot: start from all-5-landed state (/tmp/w/m1.st, bot frame 550), real inputs only. arg = JSON
import sys,json
from bot import *
from geo2 import g as gnd
a=json.loads(sys.argv[1]); tag=a['tag']; os.makedirs(E+'run_'+tag+'/state',exist_ok=True)
import shutil; shutil.copy('/tmp/w/'+a.get('from','m1')+'.st',E+'run_'+tag+'/state/r.st')
e=Emu('/tmp/w/snap.z64',tag); b=T2(e)
NM={'3158':'A','d818':'B','1398':'C','ba58':'D','f5d8':'E'}
G_={k:tuple(v) for k,v in dict(A=(120,4500),B=(-20,4470),C=(50,4540),E=(130,4450),**a.get('goal',{})).items()}
st=dict(off=4000,pz=None,until={},last=-99,ev=[],n=0,cur=None,t0=0); LOG=[]; step=a.get('step',480); gap=a.get('gap',14); K0=a.get('k0',550)-8
def cb(e):
    if e.f==4: e.load('r.st'); return
    if e.f<8: return
    k=e.f+K0; S=snap(e); E_=S['eye']; off=st['off']; P={}
    for q in S['p']:
        n=NM.get(hex(q['obj'])[-4:])
        if n and q['id']==7: P[n]=(q['P'][0],q['P'][1],q['P'][2]+off,q['flags'],q['ud'][32])
    ez=E_[2]+off; LOG.append((k,(E_[0],E_[1],ez),P,items(e),e.w(0x80382C64))); v=0
    if 'ap' in a and k<a.get('lureend',935):
        i=st['n']
        if i<len(a['ap']) and k>=a['ap'][i][0]:
            x,z=a['ap'][i][1:]; r=b.solve(S,(x,gnd(x/100,z/100)[0]*100,z-off))
            if r:
                _,ey,ep=b.track(S,*r); cl=lambda q:int(max(-80,min(80,q))); v=((cl(-ey*330)&255)<<16)|((cl(-ep*330)&255)<<24)
                if abs(ey)<.06 and abs(ep)<.07 and k-st['last']>gap: st['last']=k; st['n']+=1; v|=A; st['ev'].append((k,'apple',x,z))
        elif len(LOG)>12 and a.get('back',1):   # nothing to throw: look back along the track to slow the cart
            q=LOG[-10][1]; yb=math.atan2(q[0]-E_[0],q[2]-ez); cy,cp=b.view(S); ey=wrap(yb+a.get('bo',.4)-cy); cl=lambda q:int(max(-80,min(80,q))); v=(cl(-ey*170)&255)<<16
    elif k<a.get('lureend',935):
        c=[]
        for n in a.get('who','ABCE'):
            if n not in P or st['until'].get(n,0)>k: continue
            g=G_[n]; d=math.dist(g,(P[n][0],P[n][2]))
            if d>a.get('near',90): c.append((d,n))
        if st['cur'] and st['cur'] not in [x[1] for x in c]: st['cur']=None
        if c and not st['cur']: st['cur']=max(c)[1]; st['t0']=k
        n=st['cur']
        if n:
            g=G_[n]; p=P[n]; d=math.dist(g,(p[0],p[2])); L=min(d,step); u=L/d if d else 0
            T=(p[0]+(g[0]-p[0])*u,p[2]+(g[1]-p[2])*u); h=p[1]+(a.get('gy',150)-p[1])*u
            r=b.solve(S,(T[0],h,T[1]-off))
            if r:
                v,ey,ep=b.track(S,*r); cl=lambda q:int(max(-80,min(80,q))); v=((cl(-ey*330)&255)<<16)|((cl(-ep*330)&255)<<24)
                if abs(ey)<.06 and abs(ep)<.07 and k-st['last']>gap:
                    fl=math.dist((E_[0],ez),T)/48; st['last']=k; st['until'][n]=k+fl+L/5.2*a.get('w',.85)+8; st['cur']=None; v|=A; st['ev'].append((k,'apple',n,[round(T[0]),round(T[1])]))
                    for m in 'ABCE':
                        if m!=n and m in P and st['until'].get(m,0)<=k and math.dist(T,(P[m][0],P[m][2]))<520: st['until'][m]=k+fl+math.dist(T,(P[m][0],P[m][2]))/5.2*.85+8
    if k-st['last']<3 and k>st['last']: v|=A
    fl=a.get('flute')
    if fl and fl<=k<fl+3: v|=CD
    pk=a.get('photo')
    if pk and k>=pk:
        v&=~A&0xffffffff
        W=[n for n in a.get('fr','ABCDE') if n in P]; an={n:math.atan2(P[n][0]-E_[0],P[n][2]-ez) for n in W}; ds={n:math.dist((P[n][0],P[n][2]),(E_[0],ez)) for n in W}
        m=min(ds,key=ds.get); rel=[wrap(an[n]-an[m]) for n in W]; mid=(max(rel)+min(rel))/2; sp=max(rel)-min(rel)
        yaw=an[m]+mid*a.get('mix',.8); pit=math.atan2(P[m][1]+a.get('ph',50)-E_[1],ds[m])
        cy,cp=b.view(S); ey=wrap(yaw-cy); ep=pit-cp; zoomed=k>=a.get('zoom',pk+20); GZ=a.get('gz',170)
        st['jx']=max(-60,min(60,st.get('jx',0)+ey*60)) if abs(ey)<.2 else 0; st['jy']=max(-45,min(45,st.get('jy',0)+ep*60)) if abs(ep)<.2 else 0
        cl=lambda q:int(max(-80,min(80,q))); v=(v&0xffff)|((cl(-ey*GZ-st['jx'])&255)<<16)|((cl(-ep*GZ-st['jy'])&255)<<24)
        if zoomed: v|=Z
        ev=a.get('every',12); z0=a.get('zoom',pk+20)+a.get('zw',14)+a.get('so',0)
        if k>=z0 and (k-z0)%ev<3: v|=A
        if k>=z0 and (k-z0)%ev==0: st['ev'].append((k,'shot',m,round(ds[m]),'spread',round(math.degrees(sp)),'aimerr',round(ey,2),round(ep,2)))
    e.btn.value=v
    if k in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{k:05d}.png')
    if k==a.get('save'): e.save(tag+'.st')
    if k>=a.get('end',950): pickle.dump(LOG,open(f'/tmp/w/{tag}.sq','wb')); pickle.dump([e.rd(0x800B0598+i*0x3a0,0x3a0) for i in range(62)],open(f'/tmp/w/{tag}.ph','wb')); e.stop()
e.run(cb); print(*st['ev'],sep='\n')
