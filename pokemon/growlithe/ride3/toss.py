from sr import *
def rest(z,k):
    """where the newest item of world z comes to rest: x,z,steps"""
    q=cpw(z)
    j=max(range(8),key=lambda i:q.id[i]); it_=q.it[j]
    for f in range(400):
        if it_.state!=1: break
        co.itstep(q.c.blk,it_)
    return (it_.pos[0],it_.pos[2],f) if it_.state==2 else None
def toss(w,k,x,zz,secs=5,sd=1,cs=(0,1,2),maxw=0):
    rg=random.Random(sd); t0=time.time(); B=(1e9,None)
    def f(a):
        L,z=steps(w,[tuple(a)]); 
        if not z.nthrow>w.nthrow: return 1e9
        r=rest(z,k); return 1e9 if r is None else math.hypot(r[0]-x,r[1]-zz)+.05*len(L)
    while time.time()-t0<secs:
        b=(1e9,None)
        for _ in range(40):
            a=[rg.choice(cs),rg.randint(4,45),rg.randint(-80,80),rg.randint(-80,80),k,0,rg.randint(0,maxw)]; v=f(a); b=min(b,(v,a),key=lambda q:q[0])
        if b[1] is None: continue
        for _ in range(80):
            a=list(b[1]); i=rg.choice((1,2,3)); a[i]+=round(rg.gauss(0,6)); a[1]=max(2,min(70,a[1])); a[2]=max(-80,min(80,a[2])); a[3]=max(-80,min(80,a[3])); b=min(b,(f(a),a),key=lambda q:q[0])
        B=min(B,b,key=lambda q:q[0])
    return B
