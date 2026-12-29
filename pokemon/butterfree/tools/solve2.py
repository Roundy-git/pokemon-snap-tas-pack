from solve import *
PX=.0052
def aimpx(r,px,dpit,n):
    """cursor px (+ = toward larger world yaw = stick left) and pitch over n steps"""
    P=int(round(px)); Y=dpit/.0001875; a=ay=0
    for i in range(n):
        k=int(round(P*(i+1)/n))-a; a+=k; y=max(-75,min(75,int(round(Y*(i+1)/n))-ay)); y=0 if abs(y)<6 else y; ay+=y
        sstep(r,'',int(-math.copysign(16*abs(k)+3,k)) if k else 0,y)
def trial(r,src,s0,px,dp,na,tstep,watch=60,btn='B'):
    r.load(src); aimpx(r,px,dp,na); late=r.steps()-s0-tstep
    while r.steps()-s0<tstep: r.step()
    v=r.view(); y0={k:a['y'] for k,a in r.abc().items()}; b,ys=r.throw(btn,watch); return late,v,b,ys,y0
def solve(r,tag,src,s0,px,dp,na,tstep,cross=(5,28),secs=80,need=150):
    t0=time.time(); seen={}
    for i in range(12):
        late,v,b,ys,y0=trial(r,src,s0,px,dp,na,tstep); m,az,el,c=b['C']; up=max(ys['C'])-y0['C']; dA=max(abs(y-y0['A']) for y in ys['A']); dB=ys['B'][-1]-y0['B']
        print(tag,'px %d dp %.3f'%(px,dp),'late',late,'yaw %.3f pit %.3f'%v[:2],'miss %.0f az %.4f el %.4f at %d'%b['C'],'A %.0f B %.0f'%(b['A'][0],b['B'][0]),'C up %.0f dA %.0f dB %.0f'%(up,dA,dB),'C y',round(y0['C']),'->',round(max(ys['C'])),flush=True)
        if m<62 and up>need and dA<30 and b['B'][0]>64: print(tag,'HIT'); return px,dp,c
        if time.time()-t0>secs: break
        seen[(px,round(dp,3))]=1; d=round(az/PX) or (1 if az>0 else -1); 
        if abs(az)>.003: px+=d
        if c<=cross[0]: dp+=.04
        elif c>cross[1]: dp-=.03
        while (px,round(dp,3)) in seen: px+=1 if az>0 else -1; dp+=.004
    return None
