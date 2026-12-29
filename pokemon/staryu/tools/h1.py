from live import *
import A
sp=min((s for s in A.spots(4) if s[1]==0 and s[2]==1),key=lambda s:abs(s[0]-.6523)); print(sp)
e=Biz('h1',secs=60); e.step(); e.load('/srv/bz/w/P2.15.State'); 
for i in range(3): e.step('Z')
sN=e.rf(M+0x28); e.step('Z R'); e.step('Z R'); sR=e.rf(M+0x28); e.step('Z'); c=getC(e); print(sN,sR,c.m,e.rf(M+0x28)); lat=e.rf(M+4)
t=time.time(); S=psrchm(c,e.rf(M+0x28),sN,sR,sp,4,100,330); print(len(S),time.time()-t,S[:5])
if S:
    n,iv=min(S,key=lambda s:s[0]); print(n,iv); import copy; s=c; sm=e.rf(M+0x28); pd=sN
    for i in range(n+3):
        X.cstep(s,sm,lat); sm=pd; r=any(a<=i<b for a,b in iv); pd=sR if r else sN
        e.step('Z R' if r else 'Z'); 
        if i>n-6 or i%25==0: q=cart(e); print(i,q['T'],'sim %.8f game %.8f'%(s.m,q['p']),s.m==np.float32(q['p']),X.hitj(s,0)&255,[round(v) for v in q['eye']],[(p['beh'],round(math.hypot(p['x']-q['eye'][0],p['z']-q['eye'][2])),hex(p['st'])) for p in pokes(e,(120,))])
e.close()
