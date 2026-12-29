import sys; A=sys.argv; sys.argv=['x','c']
from pt import *; from ph import *; import ph
sys.argv=A
# h11.py tag state [(nR,kb,kz)] kset : phase 2 from K3; prints snapshot scores
tag,st=A[1:3]; YA,PA=.408,-.028; d=D('h11'+tag,st,secs=110); SN=[]; s2=299; k3=d.k-2
def first(C):
    for s,x,z in C:
        if math.hypot(1617-x,1762-z)<590: return s
for n,(nR,kb,kz) in enumerate(eval(A[3])):
    d.load(st); k3=d.k-2; k0=d.k; done=0
    while d.k<kb: d.step('R' if d.k<k0+nR else '',0,0)
    while d.k<296:
        f=first(pcur(d))
        if d.k>=k3+47 and abs(d.aim[0]-YA)<.6 and f==s2: done=1; break
        G=[(abs((first(pa(d,d.aim[0],p)) or 999)-(s2 if d.k>=k3+47 else s2-(k3+47-d.k)))*.05+abs(p-d.aim[1]),p) for p in np.arange(-.5,.1,.04)]; d.steer(YA,min(G)[1],'',mx=60,gain=250)
    if not done: print(n,'no fourth'); continue
    k4=d.k; d.sx*=.5; d.sy*=.5; d.step('A'); d.step('A'); d.save('L%s%d'%(tag,n))
    while d.k<kz: d.steer(YA,PA,'',mx=60,gain=250)
    a1=d.aim; d.sx=d.sy=0; d.save('S%s%d'%(tag,n))
    while d.k<317:
        d.step('Z',0,0)
        if d.k in(314,315,316): SN.append((tag+str(n),d.k,snap(d)))
    print(n,(nR,kb,kz),'k4',k4,'zoom aim %.3f %.3f'%a1,[(v[0],hex(v[1])) for v in d.ev if v[0]>=235 and v[2]=='3810'],'p %.4f lat %.3f'%(SN[-2][2]['p'],d.c['lat']),flush=True)
d.e.close(); pickle.dump(SN,open('h11_%s.p'%tag,'wb'))
