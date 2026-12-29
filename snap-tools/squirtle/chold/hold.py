# gather stage with C-button holds. JSON: from,k0,tag,hx(hold x),T targets, dT target for D
import sys,json,pickle
from bot import *
from geo2 import g as gnd
import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; os.makedirs(E+'run_'+tag+'/state',exist_ok=True); shutil.copy('/tmp/w/'+a.get('from','X5')+'.st',E+'run_'+tag+'/state/r.st')
e=Emu('/tmp/w/snap.z64',tag); b=T2(e); K0=a.get('k0',550)-8
CL,CR=0x200,0x100; NM={'3158':'A','d818':'B','1398':'C','ba58':'D','f5d8':'E'}
T=dict(A=(100,4470),B=(-20,4456),C=(130,4530),E=(40,4560),D=(-1750,3850)); T.update({k:tuple(v) for k,v in a.get('T',{}).items()})
st=dict(until={},last=-99,ev=[],c=0,cp=-99,saved=None,want=None,wt=0,left=0); LOG=[]; OFF=4000
clampS=lambda q:int(max(-80,min(80,q)))
def spam(k,cy,want=None):
    """C taps: cart held while turning. alternate R/L"""
    if k-st['cp']>=2: st['cp']=k; st['c']^=1; st['cb']=CR if st['c'] else CL; return st['cb']
    return 0
def turn(b,S,r,k):
    cy,cp=b.cur(S); ey=wrap(r[0]-cy); ep=r[1]-cp
    if abs(ey)>1.0:
        if k-st['cp']>=2: st['cp']=k; return (CR if ey<0 else CL),ey,ep
        return 0,ey,ep
    return ((clampS(-ey*330)&255)<<16)|((clampS(-ep*330)&255)<<24),ey,ep
def cb(e):
    if e.f==4: e.load('r.st'); return
    if e.f<8: return
    k=e.f+K0; S=snap(e); E_=S['eye']; P={}
    for q in S['p']:
        n=NM.get(hex(q['obj'])[-4:])
        if n and q['id']==7: P[n]=(q['P'][0],q['P'][1],q['P'][2]+OFF,q['flags'],q['ud'][32])
    ez=E_[2]+OFF; LOG.append((k,(E_[0],E_[1],ez),P,items(e))); v=0; hx=a.get('hx',-250)
    if st['saved']:
        if k>st['saved']+95: fin(e); return
        e.btn.value=spam(k,0); return
    D={n:math.dist(T[n],(P[n][0],P[n][2])) for n in P}
    # choose
    w=st['want']
    if w is None and k-st['last']>a.get('gap',8):
        c=[(D[n],n) for n in 'ABCE' if n in P and D[n]>a.get('tol',120) and st['until'].get(n,0)<=k]
        if c: w=max(c)[1]
        elif 'D' in P and a.get('doD',1) and (D['D']>a.get('dtol',260)) and st['until'].get('D',0)<=k: w='D'
        if w:
            p=P[w]; d=D[w]; t=T[w]; L=min(d,a.get('step',500)); u=((t[0]-p[0])/d,(t[1]-p[2])/d); ap=(p[0]+u[0]*L,p[2]+u[1]*L)
            if d<=a.get('step',500): ap=(t[0]+u[0]*35,t[1]+u[1]*35)
            for _ in range(8):
                if gnd(ap[0]/100,ap[1]/100)[1]=='7f4c00' : break
                ap=(ap[0]-u[0]*20,ap[1]-u[1]*20)
            st['want']=w; st['ap']=ap; st['wt']=k
    if w:
        ap=st['ap']; r=b.solve(S,(ap[0],gnd(ap[0]/100,ap[1]/100)[0]*100,ap[1]-OFF))
        if r is None or k-st['wt']>70: st['want']=None; st['until'][w]=k+20
        else:
            v,ey,ep=turn(b,S,r,k)
            if abs(ey)<.05 and abs(ep)<.06 and k-st['last']>14:
                v|=A; st['last']=k; st['want']=None; fl=math.dist((E_[0],ez),ap)/48+20; st['ev'].append((k,'apple',w,[round(x) for x in ap],'cart',round(E_[0])))
                for n in ('ABCE' if w!='D' else 'D'):
                    if n in P:
                        dd=math.dist(ap,(P[n][0],P[n][2]))
                        if n==w or (dd<560 and st['until'].get(n,0)<=k): st['until'][n]=k+fl+dd/5.2+a.get('eat',70)
    elif E_[0]<hx: 
        # ride on, looking back is slow; look forward = faster
        pass
    if not w:
        near=all(n in P and D[n]<a.get('ok',170) for n in 'ABCE')
        dok='D' in P and D['D']<a.get('dok',420)
        if (near and dok and E_[0]>=a.get('minx',-9999)) or k>=a.get('kmax',1250):
            st['ev'].append((k,'gathered' if near and dok else 'timeout',{n:round(x) for n,x in D.items()},'cart',round(E_[0]),round(ez))); st['saved']=k; e.save(tag+'.st')
            if not (near and dok): st['saved']=k-90
        if E_[0]>=hx or a.get('always',1): v=spam(k,0)
        elif len(LOG)>12:
            q=LOG[-10][1]; yb=math.atan2(q[0]-E_[0],q[2]-ez) if math.dist(q[::2],(E_[0],ez))>5 else -math.pi/2
            v,_,_=turn(b,S,(yb,0.),k)
    if k-st['last']<3 and k>st['last']: v|=A
    e.btn.value=v
def fin(e):
    pickle.dump((LOG,st['ev']),open(f'/tmp/w/{tag}.hs','wb')); e.stop()
e.run(cb); print(*st['ev'],sep='\n')
