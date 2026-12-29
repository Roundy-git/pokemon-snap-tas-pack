# ride: R155 -> align j -> closed-loop chain -> save after pair photo. args: tag j end_mt
from snapio import *
from bot import *
ZG=90; GO=3.03
class Btn: value=0
HY={}
def dz(u,e_,ax):
    """no correction until the error is worth it, then finish it in one movement"""
    if HY.get(ax) is None and abs(e_)>.02: HY[ax]=1
    if abs(e_)<.004: HY[ax]=None
    u=max(-80,min(80,u))
    return int(math.copysign(max(9,abs(u)),u)) if HY.get(ax) else 0
def track(s,S,yaw,p):
    cy,cp=s.cur(S); ey=wrap(yaw-cy); ep=p-cp
    s.ix=max(-20,min(20,s.ix+ey*4)) if abs(ey)<.2 else 0; s.iy=max(-20,min(20,s.iy+ep*4)) if abs(ep)<.2 else 0
    cl=lambda v:int(max(-80,min(80,v))); x=cl(-(ey*110+s.ix)); y=cl(-(ep*110+s.iy))
    return ((x&255)<<16)|((y&255)<<24),ey,ep
T2.track=track
def make(a):
    src=open('/tmp/w/emu/fullb.py').read(); s=src[src.index('RD={'):src.index("I=pickle.load")]; t=src[src.index('def cb0'):src.index('e.run(cb)')]
    t=t.replace("if e.f==2: e.load(a['load'])","pass").replace("time.time()-st['t0']>a.get('tmax',90)","False")
    t=t.replace("g=1500 if st['zf']>14 else 170","g=200 if st['zf']>14 else ZG"); assert 'g=200' in t
    q='if abs(ey)<.02 and abs(ep)<.03 and not'; assert q in t; t=t.replace(q,'if abs(ey)<.035 and abs(ep)<.045 and not')
    q="x=int(max(-80,min(80,-ey*g))); y=int(max(-80,min(80,-ep*g)))"; assert q in t; t=t.replace(q,"x=dz(-ey*g,ey,0); y=dz(-ep*g,ep,1)")
    q="v|=Zb; st['zf']+=1"; assert q in t; t=t.replace(q,"v|=(Zb if mt>=2.983 else 0); st['zf']+=(mt>=2.983)")
    return s+'\n'+t
if __name__=='__main__':
    tag=sys.argv[1]; j=int(sys.argv[2]); a=dict(tag=tag,dash=[[1.6,2.98]],go=GO,end=99999,every=0,**(json.loads(sys.argv[3]) if len(sys.argv)>3 else {}))
    e=Gm('r'+tag,secs=280); e.btn=Btn(); B=Bot(e); T=T2(e); Zb,Ab,Rb=0x20,0x80,0x1000; import os
    exec(make(a)); e.load('/srv/bz/w/R155.State'); e.log=[]; e.n=0; F=[]
    def go(v): n=e.frame(v); F.append((e.f,n,v,e.mt(),e.rf(M+4))); 
    M=0x80366BA4; go(0x1000)
    for i in range(400):
        go(0 if 3<=i<3+j else 0x1000)
        if e.mt()>=2.0: break
    e.f=131; print('anchor',e.mt(),e.n); SM=Smooth(); t0=time.time(); end=a.get('mtend',3.6225); PIC=0
    e.stop=lambda:None
    while e.f<1124 and time.time()-t0<240:
        cb0(e); go(SM(e.btn.value))
    print('END',e.f,e.n,e.mt(),e.rf(M+4)); e.save('/srv/bz/w/%s_end.State'%tag); e.shot('/srv/bz/w/%s_end.png'%tag)
    pickle.dump((e.log,F,L),open('/srv/bz/%s.p'%tag,'wb')); e.close()
