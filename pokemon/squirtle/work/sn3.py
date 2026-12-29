import sys; sys.argv=['x','1.0','.1']
src=open('sn1.py').read(); src=src[:src.index("SPT=")]; exec(src)
p=cpy(V['r']); m0=.36622; p.cp=.8; p.m=m0-.02; p.thr=0
for _ in range(12): co.step(p,0,0,0)
p.cp=.8; ms=np.unique(np.arange(m0-.0008,m0+.0006,6e-8,dtype=np.float32)); q0=None;B=[]
for m in ms:
    a=cpy(p); a.m=float(m); co.step(a,0,0,0)
    if q0 is not None and abs(a.pos[0]-q0)>12: B.append((abs(a.pos[0]-q0),m,a))
    q0=a.pos[0] if q0 is None or abs(a.pos[0]-q0)<12 else q0
c=cpy(max(B,key=lambda q:q[0])[2]); c.pitch=.2; c.yaw=.4; co.step(c,0,0,0); w=world(c)
print(c.eye[:],c.vel[:],w.v[2].cx,w.v[2].cy,w.v[2].cz)

n=C.c_int; o=(C.c_int*(3*20000))(); k=VL.hitscan(co.c,C.byref(w),0xA2,2,o,20000); H=[tuple(o[3*i:3*i+3]) for i in range(k)]; import collections; print(k,collections.Counter(h[2] for h in H).most_common(5),min(h[0] for h in H),max(h[0] for h in H),min(h[1] for h in H),max(h[1] for h in H))
VL.throwpath.restype=C.c_int
P=(C.c_float*(4*300))()
for rx,ry in (H[0][:2],H[len(H)//2][:2],(0,-50),(50,0)):
    n_=VL.throwpath(co.c,C.byref(w),0xA2,rx,ry,2,P); print(rx,ry,n_,[tuple(round(P[4*i+j]) for j in range(4)) for i in range(0,n_,1)][-6:],[tuple(round(P[4*i+j]) for j in range(4)) for i in range(0,3)])
