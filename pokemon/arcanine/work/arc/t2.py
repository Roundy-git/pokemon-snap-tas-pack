import sys; sys.path[:0]=['/srv/arc']
from t1 import *
s=sys.argv[1]; a=int(s[2:])+1; N=int(sys.argv[2]); g=G('j'+s,100); g.load(s); w=world(g); w.nrand=0; ws=bytes(w); U_=[]; RD=[]; ZS=[]; t0=time.time(); bad=0
for i in range(a,a+N):
    b,x,y=L[i]; u=(bits(b),x,y); pool=list(dict.fromkeys([u,g.up,getattr(g,'up2',g.up)])); n=g.step(b,x,y)
    if n:
        ok=None
        for sq in itertools.product(pool,repeat=min(n,3)):
            z=cpw(w); 
            for q in sq: wstep(z,*q)
            if abs(z.c.m-g.z.m)<1e-6 and max(abs(z.c.eye[k]-g.z.eye[k]) for k in range(3))<.02 and abs(z.c.yaw-g.z.yaw)<1e-4 and z.c.zoom==g.z.zoom and abs(z.c.pitch-g.z.pitch)<1e-4 and abs(z.c.ax-g.z.ax)+abs(z.c.ay-g.z.ay)<1e-4: ok=sq; break
        if ok is None: ok=(u,)*n; bad+=1
        for q in ok: wstep(w,*q); U_.append(q); ZS.append(bytes(w))
        C.memmove(C.byref(w.c),C.byref(g.z),C.sizeof(g.z)) if bad else None
    RD.append((len(U_),i,g.last,[(AK.get(m['an'],-1),m['at'],m['x']-OFFW[5][0],m['z']-OFFW[5][1],m['yaw']) for m in mons3(g)],[(q['id'],q['st'],q['p'][0]-OFFW[5][0],q['p'][1],q['p'][2]-OFFW[5][1]) for q in g.items()]))
pickle.dump((ws,U_,RD,ZS),open('cmp_%s.p'%s,'wb')); g.e.close(); print('steps',len(U_),'unmatched',bad,'nrand',w.nrand,round(time.time()-t0))
