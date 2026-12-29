from live import *
import A
e=Biz('h0',secs=40); e.step(); e.load('/srv/bz/w/P2.15.State'); 
for i in range(3): e.step('Z')
c=getC(e); print(c.m,c.ms,c.sm,c.at,list(c.tl),list(c.t),list(c.ev),list(c.ki)); X.par.argtypes=[ct.POINTER(CC),ct.c_int]
lat=e.rf(M+4); sm=c.sm
for i in range(260):
    X.cstep(c,sm,lat); r=(i//20)%2; e.step('Z R' if r else 'Z'); sm=e.rf(M+0x28); m=e.rf(M)
    g=getC(e)
    if m!=c.m or g.ms!=c.ms or list(g.t)!=list(c.t) or i%60==0: print(i,m,c.m,g.ms,c.ms,list(g.t),list(c.t),X.par(ct.byref(c),0),A.val(4,0,m)); 
    if m!=c.m: break
e.close()
