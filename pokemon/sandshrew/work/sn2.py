import sys; sys.argv=['x','1.0','.1']
src=open('sn1.py').read(); src=src[:src.index("SPT=")]; exec(src)
def hs(c,mon,kind=0xA2):
    w=world(c); o=(C.c_int*3000)(); n=VL.hitscan(co.c,C.byref(w),kind,mon,o,1000); return n,[tuple(o[3*i:3*i+3]) for i in range(min(n,1000))]
print('maxp',V['r'].maxp,V['r'].minp)
for m0 in (.3620,.36622,.42770,.42943,.46269,.49131,.49587):
  for lat in (1.0,.9,.8):
    p=cpy(V['r']); p.cp=lat; p.m=m0-.02; p.thr=0
    for _ in range(12): co.step(p,0,0,0)
    p.cp=lat; ms=np.unique(np.arange(m0-.0008,m0+.0006,6e-8,dtype=np.float32)); q0=None; best=0; nj=0
    B=[]
    for i,m in enumerate(ms):
        a=cpy(p); a.m=float(m); co.step(a,0,0,0)
        if q0 is not None and abs(a.pos[0]-q0)>12: B.append((abs(a.pos[0]-q0),m,a))
        q0=a.pos[0] if q0 is None or abs(a.pos[0]-q0)<12 else q0
    if not B: print(m0,lat,'no jump'); continue
    J=max(B,key=lambda q:q[0]); R_=[]
    for yaw in (-.6,-.4,-.2,0,.2,.4,.6):
        for pt in (0,.1,.2,.3,.4,.5,.6):
            c=cpy(J[2]); c.pitch=pt; c.yaw=yaw; co.step(c,0,0,0); n,h=hs(c,2)
            if n: R_.append((n,yaw,pt,h[len(h)//2]))
    print(m0,'lat',lat,'jump %.0f'%J[0],'n',len(B),'vel',[round(x) for x in c.vel],'hits',sorted(R_)[::-1][:4],flush=True)
