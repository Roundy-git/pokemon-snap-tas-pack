from thr import *
Kx=Ky=.000304
def sstep(r,b='',x=0,y=0):
    n=r.steps(); 
    for i in range(6):
        r.step(b if i==0 else '',x,y)
        if r.steps()!=n: break
def aim(r,dyaw,dpit,n):
    """turn the view by dyaw/dpit over n game steps"""
    X,Y=-dyaw/Kx,dpit/Ky; ax=ay=0
    for i in range(n):
        x=max(-75,min(75,int(round(X*(i+1)/n))-ax)); y=max(-75,min(75,int(round(Y*(i+1)/n))-ay)); 
        if abs(x)<7: x=0
        if abs(y)<7: y=0
        ax+=x; ay+=y; sstep(r,'',x,y)
def trial(r,src,s0,dy,dp,na,tstep,watch=60,btn='B'):
    r.load(src); aim(r,dy,dp,na); late=r.steps()-s0-tstep
    while r.steps()-s0<tstep: r.step()
    v=r.view(); y0={k:a['y'] for k,a in r.abc().items()}; b,ys=r.throw(btn,watch); return late,v,b,ys,y0
def solve(r,tag,src,s0,dy,dp,na,tstep,cross=(6,26),n=8,secs=90,need=150):
    t0=time.time()
    for i in range(n):
        late,v,b,ys,y0=trial(r,src,s0,dy,dp,na,tstep); m,az,el,c=b['C']
        up=max(ys['C'])-y0['C']; dA=max(abs(y-y0['A']) for y in ys['A'])
        print(tag,'d %.4f %.4f'%(dy,dp),'late',late,'yaw %.3f pit %.3f'%v[:2],'miss %.0f az %.4f el %.4f at %d'%b['C'],'A %.0f B %.0f'%(b['A'][0],b['B'][0]),'C up %.0f dA %.0f'%(up,dA),'C y',round(y0['C']),'->',round(max(ys['C'])),flush=True)
        if m<62 and up>need and dA<30: print(tag,'HIT'); return dy,dp,c
        if time.time()-t0>secs: break
        dy+=az*(.85 if m>1 else 0)
        if c<=cross[0]: dp+=.05
        elif c>cross[1]: dp-=.04
    return None
