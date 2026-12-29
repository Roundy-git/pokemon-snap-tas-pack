from g import *; from fs import *
OB=2149473968; KD=0.; GN=400; XO=None
def lite(e):
    ob=e.rd(OB+0x4c,8); return dict(T=e.w(0x80040CF4),s=e.w(0x80040F40),t=round(struct.unpack('>f',ob[:4])[0],2),h=ob[7]&3)
def drive(e,ev,Tend,yaw=None,pit=None,Z=None,logfull=(0,0),cap=60,ramp=4,every=2):
    """ev [(T,btn)] 3-frame presses at first frame with tick>=T; yaw(T)->target yaw or None (closed loop, slew limited)"""
    ev=sorted(ev); hold=0; b=''; L=[]; x=0; yy=0; pv=None; n=0
    while True:
        T=e.w(0x80040CF4)
        if T>=Tend: return L
        if hold<=0 and ev and T>=ev[0][0]: b=ev.pop(0)[1]; hold=3
        btn=b if hold>0 else ''; hold-=1
        if Z and T>=Z: btn=(btn+' Z').strip()
        tx=0
        if yaw:
            ty=yaw(T)
            if ty is not None:
                S=st(e); v=view(S)[0]-KD*x*abs(x); d=(ty-v+math.pi)%(2*math.pi)-math.pi; tx=max(-cap,min(cap,-d*GN)); tx=0 if abs(d)<.004 else (tx if abs(tx)>=9 else math.copysign(9,tx))
        if XO and XO[0]<=T<XO[1]: tx=XO[2]
        ty2=0
        if pit:
            q=pit(T)
            if q is not None:
                S=st(e); d2=q-view(S)[1]; ty2=0 if abs(d2)<.0015 else max(-40,min(40,d2*1200)); ty2=ty2 if abs(ty2)>=8 or ty2==0 else math.copysign(8,ty2)
        yy+=max(-ramp,min(ramp,ty2-yy)) if pit else 0; yi=int(round(yy)); yi=yi if abs(yi)>=7 else 0
        x+=max(-ramp,min(ramp,tx-x)) if yaw else 0
        xi=int(round(x)); e.step(btn,xi if abs(xi)>=7 else 0,yi); n+=1
        if n%every==0: 
            S=full(e) if logfull[0]<=e.w(0x80040CF4)<logfull[1] else {}
            S.update(lite(e)); L.append(S)
def emerg(L):
    return [(b['T'],)+tuple([rolls(a['s'],2)[0][0]*100>>16,rolls(a['s'],2)[0][1]*360>>16]) for a,b in zip(L,L[1:]) if a['h'] and not b['h']]
