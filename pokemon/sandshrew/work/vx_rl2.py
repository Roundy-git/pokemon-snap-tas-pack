from sr import *; import lure; run=lure.run
CT=C.CFUNCTYPE(C.c_float,C.c_void_p,C.c_float,C.c_float); TT=[0,0]
def real(p,y,pt):
    t=time.time(); z=W3.from_address(p)
    if z.c.blk!=3: return 0.
    s,m=scene(z); e=eye(z); b=fast(s,e,at_of(e,y,pt),m).total
    if b>max(3500,C.c_float.in_dll(AL,"CURB").value-60):
        for d in (.018,):
            c=[(y+a*d,pt+k*d) for a,k in((1,0),(-1,0),(0,1),(0,-1))]; q=max((fast(s,e,at_of(e,*x),m).total,x) for x in c)
            if q[0]>b: b=q[0]; y,pt=q[1]
    TT[0]+=time.time()-t; TT[1]+=1; return float(b)
KEEP=CT(real)
def on(f=True): AL.setcb(KEEP if f else C.cast(None,CT))
