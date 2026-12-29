exec(open('/tmp/sh/s/pl.py').read().rsplit("\nif __name__",1)[0])
def fl(q,kind,ks,i,n=48):
    """flight of an item thrown on the step just made; ks = steps of the Shellders at that step. closest approach to Shellder i"""
    it=co.throw(q,kind); o=np.array(OB[q.blk]); P=co.flight(q.blk,it,n=n)[:,:3]+o; K=np.clip(ks[i]+np.arange(len(P)),0,len(PP[i])-1); cc=np.asarray(PP[i])[K]+OFF; d=np.linalg.norm(P-cc,axis=1); j=int(d.argmin()); return P,d,j,P[j]-cc[j]
Z=0x2000; HOLD=int(os.environ.get('HOLD','1'))
def aim2(q,n,i,ks,tr=4):
    """best constant stick for n steps, then throw at Shellder i with the exact flight. returns (miss,X,Y,steps to hit)"""
    ox=oy=0.; B=None
    for t in range(tr):
        z=cpy(q); xl,xh,yl,yh=-80.,80.,-80.,80.; X=Y=0.; best=None
        for it in range(9):
            z=cpy(q); seg(z,n,cl(X),cl(Y)); a=ang(z); b=sol(wd(z),np.array(z.vel[:]),i,[k+n for k in ks]); ex=wr(b[2]+ox-a[0]); ey=b[3]+oy-a[1]; m=math.hypot(ex,ey)
            if best is None or m<best[0]: best=(m,cl(X),cl(Y),b)
            if m<.004: break
            if ex>0: xh=X
            else: xl=X
            if ey>0: yl=Y
            else: yh=Y
            X=(xl+xh)/2; Y=(yl+yh)/2
        z=cpy(q); seg(z,n,best[1],best[2]); kd=co.step(z,R|0x8000,0,0)
        if kd not in (0xA2,0xA3): return (999,best[1],best[2],0)
        P,d,j,ms=fl(z,kd,[k+n+1 for k in ks],i); jj=np.where(d<50.6)[0]
        if B is None or d[j]<B[0]: B=(float(d[j]),best[1],best[2],int(jj[0]) if len(jj) else -1)
        if d[j]<8: break
        D=np.linalg.norm(P[j]-P[0]); yw=math.atan2(P[j][0]-P[0][0],P[j][2]-P[0][2]); right=ms[0]*math.cos(yw)-ms[2]*math.sin(yw); ox-=right/D*.9; oy-=ms[1]/D*.9
    return B
def view(z): e=z.eye[:]; a=[z.at[i]-e[i] for i in range(3)]; return math.atan2(a[0],a[2]),math.asin(a[1]/math.sqrt(sum(c*c for c in a)))
def tail2(q,N,v,seed=1,its=2500,z0=False,dmax=6):
    """N steps left; zoomed view must point at v on the last one. returns list of inputs and the error"""
    ty,tp=v; rng=random.Random(seed); P=[]
    def tr(d,x0,y0,x1,y1):
        z=cpy(q); H=min(HOLD,max(0,N-d-1)); rc=[(R,cl(x0),cl(y0))]*d+[(R|Z,cl(x1),cl(y1))]*(N-d-H)+[(R|Z,0,0)]*H
        for a in rc: co.step(z,*a)
        yw,pt=view(z); return wr(ty-yw),tp-pt,rc
    for it in range(its):
        if it<500: c=[0 if z0 else rng.randint(0,dmax),*[rng.uniform(-80,80) for _ in range(4)]]
        else: b=rng.choice(P[:8])[1]; c=[0 if z0 else max(0,min(dmax,b[0]+rng.choice([0,0,0,1,-1]))),*[max(-80,min(80,a+rng.gauss(0,8*(1-it/its)))) for a in b[1:]]]
        ex,ey,rc=tr(*c); P.append((math.hypot(ex,ey)+.0002*max(0,c[0]-2)+.00001*sum(abs(a) for a in c[1:]),c,ex,ey))
        if it%40==0 or it==499: P.sort(key=lambda a:a[0]); P=P[:30]
    P.sort(key=lambda a:a[0]); s,c,ex,ey=P[0]; return tr(*c)[2],(ex,ey),c
