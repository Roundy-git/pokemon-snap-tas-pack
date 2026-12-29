from lib2 import *
import numpy as np
sys.path.insert(0,'/tmp/w/emu')
class Cam:
    """slew limited stick: rate rad per input at full deflection is lin*v"""
    def __init__(s,mx=80,sl=12): s.x=s.y=0; s.mx=mx; s.sl=sl
    def step(s,wx,wy):
        s.x+=max(-s.sl,min(s.sl,max(-s.mx,min(s.mx,wx))-s.x)); s.y+=max(-s.sl,min(s.sl,max(-s.mx,min(s.mx,wy))-s.y)); return int(round(s.x)),int(round(s.y))
def prof(err,g,cur,sl):
    # stick wanted so that ramping down still lands: v^2/(2sl)*g ~ err
    a=abs(err)/g; v=math.sqrt(2*sl*a+sl*sl/4)-sl/2; return math.copysign(min(v,a),err)
def ret(e):
    c=cam(e); return ang([*c[:3],*[e.rf(0x80382c1c+4*i) for i in range(3)]])
def T(e): return e.w(0x80040CF4)
KF=int(os.environ.get('KF','0')); EX=0; CU={}
TR=[]
def hold(e,Tpress,first='L'):
    if 'HOLD' in os.environ:
        N,KF_,W,M=map(int,os.environ['HOLD'].split(',')); y=0
        for n in range(N):
            c=('C_Left','C_Right')[n%2] if n<2*KF_ else ('C_Left' if n==2*KF_ or n%2 else 'C_Right')
            for k in range(9):
                y=min(54,y+9) if n>=N-M else 0
                e.go(c if k==0 else '',2,0,y)
        e.go('',W,0,y); return N
    n=0
    while T(e)<Tpress-17 or n==0:
        e.go(('C_Left','C_Right')[n%2] if n<2*KF else ('C_Left' if n==2*KF or n%2 else 'C_Right'),2); e.go('',16); n+=1
        if Tpress-T(e)<9: break
    while T(e)<Tpress: e.go()
    return n
def photo_rec(e,i=2): return e.rd(0x800B0598+0x3a0*i,0x3a0)
def run(e,S,Tp,Tthrow,yw,pt,Tph,ay,ap,v=1,save=None,cont=False):
    """hold, face front, raise view, throw apple at Tthrow with view (yw,pt), zoom, aim (ay,ap), photo at Tph"""
    key=(S,Tp)
    if cont: e.go(); hold(e,Tp); CU[key]=(0,None)
    if key not in CU: lo(e,S); e.go(); n=hold(e,Tp); CU[key]=(n,list(e.log)); e.save('/srv/bz/w/cu_%s.State'%e.tg)
    n,l0=CU[key]
    if not cont: lo(e,'cu_%s'%e.tg)
    e.go(); e.log=(list(l0) if l0 else [])+e.log; s=e.st(); 
    if v: print('hold turns',n,'T',s['T'],'z',round(s['z'],1),flush=True)
    C=Cam(); C.y=54 if os.environ.get('HOLD','0,0,0,0').split(',')[3]!='0' else 0; e.go('C_Up',2,0,C.y); e.go('',6,0,C.y)
    while T(e)<Tthrow:
        y,p=ret(e); fr=abs(ang(cam(e))[0])<.02; ey,ep=yw-y,pt-p
        if not fr: ey=0
        x_,y_=C.step(0 if abs(ey)<.005 else math.copysign(18 if abs(ey)<.018 else 34,-ey),prof(ep,.00059,C.y,12))
        if abs(ey)<.005: C.x=x_=0
        elif abs(ey)<.018: x_=int(math.copysign(17,-ey)); C.x=x_
        e.go('',2,x_ if abs(x_)>=16 else 0,y_ if abs(y_)>7 else 0)
    y,p=ret(e); s=e.st(); c=cam(e)
    if v: print('throw T',s['T'],'z',round(s['z'],1),'yaw %.3f pitch %.3f'%(y,p),'eye',[round(q,1) for q in c[:3]],flush=True)
    e.go('A',2); C=Cam(60,12); hits={}; last={}
    while T(e)<Tph:
        y,p=ang(cam(e)); ey,ep=ay-y,ap-p
        x_,y_=C.step(prof(-ey,.0003125,C.x,12),prof(ep,.0001875,C.y,12)); e.go('Z',2,x_ if abs(x_)>7 else 0,y_ if abs(y_)>7 else 0)
        TR.append((T(e),*[round(v,1) for v in cam(e)[:3]])) 
        for k,z in e.zub().items(): last.setdefault(k,[]).append((T(e),round(z['y'],1)))
    if EX: e.go("Z",EX)
    y,p=ang(cam(e)); s=e.st(); zz=e.zub()
    if v: print('photo T',s['T'],'z',round(s['z'],1),'yaw %.3f pitch %.3f'%(y,p),flush=True)
    if save: e.save('/srv/bz/w/%s.State'%save); e.shot('/srv/bz/w/%s.png'%save)
    e.go('Z A',2); e.go('Z',10); r=photo_rec(e); return r,last
if __name__=='__main__':
    S,Tp,Tt,yw,pt,Tph,ay,ap=sys.argv[1],*map(float,sys.argv[2:9]); e=start('r1','S11_31_1_8'); r,last=run(e,S,Tp,Tt,yw,pt,Tph,ay,ap,save='r1')
    pickle.dump((r,last,e.log),open('r1.p','wb')); e.close()
    from oracle import prun,getpk
    for i in range(3): print(getpk(r,i),struct.unpack('>I',r[0x20+24*i:0x24+24*i])[0]>>19)
    print('eye',struct.unpack('>6f',r[8:32])); print(prun([r]))
    for k,l in last.items(): print(k,l[::3][-20:])
