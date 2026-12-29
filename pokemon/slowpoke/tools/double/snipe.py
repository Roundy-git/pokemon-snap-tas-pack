from s2bot import *
P=.0050
def si(e,a): v=int.from_bytes(e.rd(a,4),'big'); return v-(1<<32) if v>>31 else v
def snipe(b,T,tolx=1.6,toly=4,minT=0,nmax=200,tr=None,adj=(0,0),ld=14):
    """coarse turn with the crosshair at the edge, release a little past the target, let the ride drift the view back through it; one small tap sets the height so both line up on the same tick"""
    T=(T[0],0,T[1]); qx=qy=99; mode='c'; r=None; q=-.0013; H=[]; tapped=False; b.x=b.y=0; stab=0; YL=[]; lastRX=None
    for i in range(nmax):
        s=b.st(); w=solve(b.e,s,T); cy,cp=cur(b.e,s['E']); d=w[2]; lob=w[1] is None; up=.75 if lob else w[1]; ey,ep=wrap(w[0]-cy)+adj[0],up-cp+adj[1]; gw=solve(b.e,s,(T[0]+10*math.sin(w[0]),0,T[2]+10*math.cos(w[0])));g=max(250.,10/max(1e-4,abs(gw[1]-up))) if gw[1] is not None and not lob else 2000.; RX=si(b.e,0x80382C14); ya=b.e.rf(0x80382C2C)
        H.append((ey,ep,qx,qy,wrap(w[0]-s['yaw']-b.e.rf(0x80382CC8)),up)); stab=stab+1 if RX==lastRX else 0
        if len(H)>5: 
            r_=wrap(H[-1][4]-H[-5][4])/4
            if abs(r_)<.03: r=r_
        if len(H)>7 and abs(H[-1][5]-H[-7][5])<.07: q=(H[-1][5]-H[-7][5])/6
        lastRX=RX; tolX=max(tolx,.55*abs(r or 0)*d); rr=r if r is not None and abs(r)>2e-4 else (.0003 if r is None or r>=0 else -.0003)
        left=max(0,minT-s['T']); ts=-ey/rr
        if tr is not None: tr.append((mode,s['T'],round(ey,4),round(ep,4),RX,round(ya,3),round(rr,5),round(q,5),round(ts,1)))
        if mode=='n' and qx>=3 and qy>=3 and left<=0 and not lob and abs(ey+rr*.5)*d<tolX and abs(ep+q*.5)*g<toly: return True,(ey*d,ep*g),s
        X=Y=0; sd=math.copysign(1,rr)
        if mode=='c':
            aim_=-rr*(ld+max(0,left-ld)); D=ey-aim_       # D: how much ey has to fall
            need=RX-D/P
            if abs(RX)<=50 and abs(need)<=47 and abs(D)<.05 and abs(b.x)<7: mode='n'
            else:
                sg=-math.copysign(1,D) if abs(RX)<=50 else math.copysign(1,RX)
                e=sg*.060-D
                if e*sg>.010 or abs(RX)<=50: v=sg*max(8,min(80,sg*(e/5-rr)/.0003)); b.x+=max(-8,min(8,v-b.x)); X=int(round(b.x)); X=X if abs(X)>=7 else int(sg*7)
                else: mode='r'; b.x=0
        elif mode=='r' and stab>=2: mode='n' if abs(RX-(ey+rr*8)/P)<=50 else 'c'
        if mode=='n' and qx>=3 and stab>=2:
            want=max(6,left+1); k=0
            if ts<2.5 and not(abs(ey)*d<tolx+abs(rr)*d and qy>=2 and abs(ep)*g<toly*2): k=max(1,round((want+2-ts)*abs(rr)/P)); dirn=-sd   # push back so it drifts through again
            elif ts>want+4+P/abs(rr): k=max(1,int((ts-want-3)*abs(rr)/P)); dirn=sd
            if k:
                k=min(4,k); nx=RX+dirn*k
                if abs(nx)>50 and abs(nx)>abs(RX): mode='c'
                else: X=int(-dirn*-1*[0,16,33,49,65][k]) if False else int(dirn*[0,16,33,49,65][k]); tapped=False
        # height
        if abs(ep+q*2)>.012 or abs(b.y)>30: v=max(-80,min(80,(ep/6+q)/.00031)); b.y+=max(-12,min(12,v-b.y)); Y=int(round(b.y)) if abs(b.y)>=7 else 0
        else:
            b.y=0; tt=ts if mode=='n' and 3.4<=ts<=11 and X==0 and qx>=2 else (4 if mode!='n' or X else None)
            if tt is not None and qy>=3:
                pe=ep+q*tt
                if abs(pe)*g>toly*.25:
                    best=None
                    for v in [0]+list(range(7,70))+[-v for v in range(7,70)]:
                        dp=.015*v/80+(int(100*(ya-.02*v/80))-int(100*ya))*-P if v else 0
                        c=abs(pe-dp)
                        if best is None or c<best[0]-2e-5: best=(c,v)
                    Y=best[1]
        YL.append(Y); b.e.step('',X,Y); qx=0 if X else qx+1; qy=0 if Y else qy+1
    return False,(ey*d,ep*g),s
def face(b,T):
    for _ in range(3):
        s=b.st(); w=solve(b.e,s,(T[0],0,T[1])); e=wrap(w[0]-cur(b.e,s['E'])[0])
        if abs(e)<.8: return
        b.press('C_Right' if e<0 else 'C_Left'); b.wait(15)
if __name__=='__main__':
    L=pickle.load(open('sn0.log','rb')); b=SB('sn'+sys.argv[1],'sn0.State',L[0],secs=60); b.old=[]; n0=[o for o,_ in items(b.e)]
    for T in [((5492,-2446),(5480,-2300)),((5470,-2200),(5490,-2060)),((5492,-2600),(5519,-2690))][int(sys.argv[1])]:
        for dl in(0,60):
            l=pickle.load(open('sn0.log','rb')); b.load('sn0.State',l[0]); t0=b.st()['T']; tr=[]; ok,er,s=snipe(b,T,minT=t0+dl,tr=tr); b.press('A'); land,tl,_=b.water(n0)
            print(T,ok,'took',s['T']-t0,'err',[round(v,2) for v in er],'landing error',land and [round(land[0]-T[0],2),round(land[1]-T[1],2)],flush=True)
            if dl==0: print(*tr[-60:],sep='\n')
    b.e.close()
