import sys; A_=sys.argv[1:]; sys.argv=['x','1.0','.1']
src=open('sn1.py').read(); src=src[:src.index("for n,y in V.items()")]; exec(src)
def hs(c,mon,kind=0xA2):
    w=world(c); o=(C.c_int*3000)(); n=VL.hitscan(co.c,C.byref(w),kind,mon,o,1000); return n
def spot(m0,lat,v='r',lead=12):
    p=cpy(V[v]); p.cp=lat; p.m=m0-.006; p.thr=0
    for _ in range(lead): co.step(p,0,0,0)
    p.cp=lat; ms=np.unique(np.arange(m0-.0008,m0+.0003,6e-8,dtype=np.float32)); X=[]
    for m in ms: a=cpy(p); a.m=float(m); co.step(a,0,0,0); X.append((a.pos[0],a.pos[2]))
    X=np.array(X); med=X[np.argsort(X[:,0])][len(X)//2]; pr=np.polyfit(np.arange(len(X)),X[:,0],1); D=np.abs(X[:,0]-np.interp(np.arange(len(X)),np.arange(0,len(X),50),[np.median(X[max(0,i-60):i+61,0]) for i in range(0,len(X),50)])); i=int(np.argmax(D)); a=cpy(p); a.m=float(ms[i]); co.step(a,0,0,0); return a,D[i],int((D>D[i]*.7).sum())
if __name__=='__main__':
  for m0 in [float(x) for x in A_[0].split(',')]:
    for lat in (1.0,.8):
      for v in ('r',):
        a,J,n=spot(m0,lat,v); out=[]
        for mon in (2,1):
            R_=[]
            for yaw in (-.6,-.2,.2,.6):
                for pt in (0,.25,.5):
                    c=cpy(a); c.pitch=pt; c.yaw=yaw; co.step(c,0,0,0); k=hs(c,mon)
                    if k: R_.append((k,yaw,pt))
            out.append((NMN[mon],sorted(R_)[::-1][:2]))
        print(m0,'lat',lat,v,'jump %.0f'%J,'nwin',n,'pos',[round(x) for x in c.pos[:]],'vel',[round(x) for x in c.vel],out,flush=True)
