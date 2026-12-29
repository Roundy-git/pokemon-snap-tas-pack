from gb import *
WA=(5069.1,172.8,-1322.0); WB=(5240.8,97.4,-593.9)
G=1.24/4; V=25.0   # per logic step
def curdir(e,E):
    g=[e.rf(0x80382C1C+4*i) for i in range(3)]; d=(g[0]-E[0],g[1]-E[1],g[2]-E[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
def solve(e,E,W):
    cv=[e.rf(0x80382CA0+4*i) for i in range(3)]; dx,dy,dz=[W[i]-E[i] for i in range(3)]; tf=math.hypot(dx,dz)/24
    for _ in range(8):
        hx,hz=dx-cv[0]*tf,dz-cv[2]*tf; yy=dy-cv[1]*tf; d=math.hypot(hx,hz); q=G*d*d/(2*V*V); D=d*d-4*q*(q+yy)
        if D<0: return None
        p=math.atan((d-math.sqrt(D))/(2*q)); tf=d/(V*math.cos(p))
    return math.atan2(hx,hz),p,tf
class Aim:
    """slew limited stick toward a cursor direction"""
    def __init__(s,lim=60,sl=8,K=130): s.x=s.y=0; s.ix=s.iy=0; s.lim=lim; s.sl=sl; s.K=K
    def go(s,ey,ep,zoom=False):
        if zoom: kx,ky=.35/.0003125,.35/.0001875
        else: kx=ky=s.K
        def f(er,k,c,dz): 
            t=0 if abs(er)<dz else math.copysign(max(9,min(s.lim,abs(er)*k)),er); return c+max(-s.sl,min(s.sl,t-c))
        s.x=f(-ey,kx,s.x,.002 if not zoom else .00025); s.y=f(ep,ky,s.y,.002 if not zoom else .00015); return int(s.x),int(s.y)
def ride(e,P,save=None,shots={},verbose=False,state='V80'):
    """P: cb list of (T,button); TB,TA throw times; TZ zoom; TP photo; YAW,PIT final; OB,OA aim offsets; TL when to look at B; TT when to leave B"""
    e.load('/srv/bz/w/%s.State'%state); e.c={}; e.log=[]; L=[]; am=Aim(lim=P.get("lim",70),sl=P.get("sl0",10),K=P.get("K",260)); thrown=[]; zoom=P.get('z0',0); ph0=e.rd(0x800B0598,0x3a0*3); done=0
    while True:
        t=T(e); b=''; x=y=0; v=cam(e)
        for Tc,k in P['cb']:
            if Tc<=t<Tc+4: b=k
        if v and P['TL']<=t:
            a=ang(e); E=a[2]
            if t<P['TB'] or t<P['TA'] and t>=P['TT']:
                W,O=(WB,P.get('OB',(0,0,0))) if t<P['TB'] else (WA,P.get('OA',(0,0,0))); W=[W[i]+O[i] for i in range(3)]; s=solve(e,E,W); c=curdir(e,E)
                if s:
                    ey,ep=wrap(s[0]-c[0]),s[1]-c[1]; x,y=am.go(ey,ep)
                    if t+2>=(P['TB'] if t<P['TB'] else P['TA']) and len(thrown)<(1 if t<P['TB'] else 2): b='B'; thrown.append((t,round(ey,3),round(ep,3),round(s[2],1))); x=y=0
                    elif t<P['TT'] and 0: pass
            elif t<P['TT']: x,y=am.go(0,0)
            elif t>=P['TZ']:
                b='Z'
                if zoom==0: am=Aim(sl=P.get('sl',10),lim=70)
                zoom+=1
                if 'nud' in P:
                    n=P['nud']; i=zoom-P.get('z0',0)-3; x,y=n[i] if 0<=i<len(n) else (0,0)
                elif zoom>10 and t<P['TP']-1: x,y=am.go(wrap(P['YAW']-a[0]),P['PIT']-a[1],True)
                elif zoom<=10: x=y=0
            else:
                c=curdir(e,E); x,y=am.go(wrap(P.get('YAW0',P['YAW'])-c[0]),P.get('PIT0',P['PIT'])-c[1])
        if t>=P['TP']-1: b='Z A' if done<2 else 'Z'; x=y=0; done+=1
        if thrown and t<thrown[-1][0]+4: b='B'
        gs=[(g['p'],g['yaw'],g['t']) for g in geos(e)]; L.append((t,cart(e),ang(e) if v else None,gs,items(e)))
        if save and t>=save[0]: e.save('/srv/bz/w/%s.State'%save[1]); save=None
        e.step(b,x,y)
        for ts,fn in list(shots.items()):
            if T(e)>=ts: e.shot(fn); shots.pop(ts)
        if done>14: break
    ph=e.rd(0x800B0598,0x3a0*3); return L,ph,thrown,list(e.log)
def photo_info(ph):
    v=struct.unpack('>6f',ph[8:32]); d=[v[i+3]-v[i] for i in range(3)]; g=[]
    for i in range(12):
        r=struct.unpack('>I5f',ph[0x20+24*i:0x38+24*i])
        if r[0]>>19==74: g.append(((r[0]>>13)&63,round(r[1],2),[round(c,1) for c in r[2:5]],round(r[5],3)))
    return dict(E=v[:3],yaw=math.atan2(d[0],d[2]),pit=math.asin(d[1]/20),g=g)
def hits(L):
    out=[]
    for k,w in ((0,'A'),(1,'B')):
        for i in range(1,len(L)):
            p,q=L[i-1][3],L[i][3]
            if len(p)>=2 and len(q)>=2 and abs(p[-2+k][0][0]-q[-2+k][0][0])>.01: out.append((w,L[i][0],round(q[-2+k][2],2))); break
    return out
