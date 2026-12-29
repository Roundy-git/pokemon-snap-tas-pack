# final apples + C hold + zoom + shots, from a gathered state. real inputs only
import sys,json,pickle
from bot import *
from geo2 import g as gnd
import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; os.makedirs(E+'run_'+tag+'/state',exist_ok=True); shutil.copy('/tmp/w/'+a['from']+'.st',E+'run_'+tag+'/state/r.st')
e=Emu('/tmp/w/snap.z64',tag); b=T2(e); OFF=4000; CL,CR=0x200,0x100
NM={'3158':'A','d818':'B','1398':'C','ba58':'D','f5d8':'E'}
st=dict(n=0,last=-99,cp=-99,c=0,ev=[],zk=None,jx=0,jy=0); LOG=[]; clampS=lambda q:int(max(-80,min(80,q)))
def turn(S,r,k):
    cy,cp=b.cur(S); ey=wrap(r[0]-cy); ep=r[1]-cp
    if abs(ey)>1.0:
        if k-st['cp']>=2: st['cp']=k; return (CR if ey<0 else CL),ey,ep
        return 0,ey,ep
    g=a.get('ig',0)
    st['ii']=max(-60,min(60,st.get('ii',0)+ey*g)) if abs(ey)<.3 else 0; st['ij']=max(-45,min(45,st.get('ij',0)+ep*g)) if abs(ep)<.3 else 0
    return ((clampS(-ey*330-st['ii'])&255)<<16)|((clampS(-ep*330-st['ij'])&255)<<24),ey,ep
def cb(e):
    if e.f==4: e.load('r.st'); return
    if e.f<8: return
    k=e.f-8; S=snap(e); E_=S['eye']; P={}; ez=E_[2]+OFF
    for q in S['p']:
        n=NM.get(hex(q['obj'])[-4:])
        if n and q['id']==7: P[n]=(q['P'][0],q['P'][1],q['P'][2]+OFF,q['flags'],q['ud'][32])
    LOG.append((k,(E_[0],E_[1],ez),P,items(e))); v=0; i=st['n']; ap=a['ap']
    an={n:math.atan2(P[n][0]-E_[0],P[n][2]-ez) for n in P}; ds={n:math.dist((P[n][0],P[n][2]),(E_[0],ez)) for n in P}
    grp=[n for n in 'ABCE' if n in P]; m=min(grp,key=ds.get)
    if st['zk'] is None:
        if i<len(ap) and k>=ap[i][0] and k<a['tz']:
            x,z=ap[i][1:]; r=b.solve(S,(x,gnd(x/100,z/100)[0]*100,z-OFF))
            if r is None: st['n']+=1
            else:
                v,ey,ep=turn(S,r,k)
                if abs(ey)<.06 and abs(ep)<.07 and k-st['last']>14: v|=A; st['last']=k; st['n']+=1; st['ev'].append((k,'apple',round(x),round(z),'cart',round(E_[0])))
        elif k<a['tz'] :
            if E_[0]>=a.get('xh',-9999)-(25 if a.get('dash') and st.get('dd') else 0):
                st['dd']=1
                if k-st['cp']>=2: st['cp']=k; st['c']^=1; v=CR if st['c'] else CL
            elif len(LOG)>12:
                q=LOG[-10][1]; yb=math.atan2(q[0]-E_[0],q[2]-ez) if math.dist(q[::2],(E_[0],ez))>5 else -math.pi/2; v,_,_=turn(S,(yb,0.),k)
                if a.get('dash') and i>=len(ap) and k-st['last']>4: v|=0x1000
        else:   # point at the group, ride to xp, then zoom
            ref=an[m]+wrap(an['D']-an[m])*a['mix'] if 'D' in P else an[m]
            cy,cp=b.view(S); ey=wrap(ref-cy)
            if abs(ey)>1.0:
                if k-st['cp']>=2: st['cp']=k; v=CR if ey<0 else CL
            else:
                v=((clampS(-ey*250)&255)<<16)|((clampS(-(math.atan2(P[m][1]+a['ph']-E_[1],ds[m])-cp)*250)&255)<<24)
                if (abs(ey)<.12 and E_[0]>=a['xp']) or k>a['tz']+120: st['zk']=k
        if k-st['last']<3 and k>st['last']: v|=A
    if st['zk'] is not None:
        if st['zk']==k: st['m']=m
        ref=an[m]+(wrap(an['D']-an[m])*a['mix'] if 'D' in P else 0)+a.get('dy',0); pit=math.atan2(P[m][1]+a['ph']-E_[1],ds[m]); cy,cp=b.view(S); ey=wrap(ref-cy); ep=pit-cp
        st['jx']=max(-60,min(60,st['jx']+ey*60)) if abs(ey)<.2 else 0; st['jy']=max(-45,min(45,st['jy']+ep*60)) if abs(ep)<.2 else 0
        v=((clampS(-ey*170-st['jx'])&255)<<16)|((clampS(-ep*170-st['jy'])&255)<<24)|Z
        d=k-st['zk']-16-a.get('so',0); ev=6
        if d>=0 and d%ev<3: v|=A
        if d>=0 and d%ev==0: st['ev'].append((k,'shot',m,round(ds[m]),'cart',round(E_[0]),'err',round(ey,2),round(ep,2)))
        if d>=a.get('win',54):
            pickle.dump(LOG,open(f'/tmp/w/{tag}.sq','wb')); pickle.dump([e.rd(0x800B0598+i*0x3a0,0x3a0) for i in range(62)],open(f'/tmp/w/{tag}.ph','wb')); e.stop()
    e.btn.value=v
    if k==a.get('save'): e.save(tag+'.st')
    if a.get('save') and k>=a['save']+95: pickle.dump(LOG,open(f'/tmp/w/{tag}.sq','wb')); e.stop()
    if k in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{k:05d}.png')
    if k>700: e.stop()
e.run(cb); print(*st['ev'],sep='\n')
