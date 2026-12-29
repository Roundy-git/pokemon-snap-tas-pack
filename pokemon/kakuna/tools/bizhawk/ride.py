from lib import *
sys.path.insert(0,'/tmp/w'); import ks, numpy as np
ms=ks.ms; mid=(ks.a0+ks.b1)/2; dm=np.gradient(mid,axis=0); TY=np.unwrap(np.arctan2(dm[:,0],dm[:,2]))
tang=lambda m: float(np.interp(m,ms,TY))
wrap=lambda a:(a+math.pi)%(2*math.pi)-math.pi
PH=0x800B0598
class Stick:
    def __init__(s,sl=3,lim=60): s.x=s.y=0.; s.sl=sl; s.lim=lim
    def go(s,wx,wy):
        c=lambda w,v: v+max(-s.sl,min(s.sl,max(-s.lim,min(s.lim,w))-v)); s.x=c(wx,s.x); s.y=c(wy,s.y); return int(round(s.x)),int(round(s.y))
def h(err,K,dz,mn=8): return 0 if abs(err)<dz else math.copysign(mn+abs(err)*K,err)
def ride(e,P,log=None):
    """from the loaded state. P: rel (ls to release R), ro(right look offset), mz (progress to zoom), yaw,pit,Tph,trig"""
    sk=Stick(P.get('sl',2.5),P.get('lim',60)); done=None; z=False; L=[]; ph0=e.rd(PH,0x3a0*4); mphot=None; per=P.get('hold',3)
    for i in range(P.get('max',700)):
        s=st(e); m=s['k']+s['p']; ls=s['ls']; s['m']=m; 
        if P.get('pk') and i%P['pk']==0: s['P']=poks(e,(14,))
        b=''
        if ls<P['rel']: b='R'
        z=z or m>=P['mz'] 
        if z: b+=' Z'; ty,tp=P['yaw'],P['pit']; K=P.get('Kz',420); dz=.0012
        else:
            ty=tang(m)-P['ro']*(1 if s['c']<P.get('cd',.97) else 0); tp=P.get('p0',0.); K=70; dz=.02
            if m<P.get('mst',1.31): ty=s['yaw']; tp=s['pit']
        x,y=sk.go(-h(wrap(ty-s['yaw']),K,dz),h(tp-s['pit'],K,dz))
        if abs(x)<7: x=0
        if abs(y)<7: y=0
        s['x'],s['y']=x,y; L.append(s)
        T=ls-P['trig']
        if done is None and T>=P['Tph'] : done=i
        if done is not None and i<done+per: b+=' A'
        if done is not None and i==done and P.get('shot'): e.shot(P['shot'])
        e.step(b.strip(),x,y)
        if done is not None and i>=done+per+10: break
    p=e.rd(PH,0x3a0*4); new=[p[j*0x3a0:(j+1)*0x3a0] for j in range(4) if p[j*0x3a0:(j+1)*0x3a0]!=ph0[j*0x3a0:(j+1)*0x3a0]]
    return L,new
