from lib import *; import os
k=int(sys.argv[1]); e=open_('s4%d'%k); t0=time.time()
G=[(24,n,-60,x) for n in (8,11,14) for x in (0,-25,25,-50)]
if len(sys.argv)>2: G=eval(sys.argv[2])
for d,n,y,x in G[k::3]:
    e.load(W+'k2.State'); L=[]
    def st(*a): e.step(*a); L.append(a)
    for i in range(d-n): st()
    for i in range(n): st('',x,y)
    st('B',x,y); h=None
    for i in range(65):
        st('',0,0)
        if i==1: T0=T(e); cc=cart(e); A,E=cc['at'],cc['eye']
        if i>20: h=AN.get(mons(e)[1]['anim'],'HIT')
        if h in('run','HIT'): break
    it=items(e); p=[round(v) for v in it[-1]['p']] if it else None
    print(d,n,y,x,'thr',T0,'yaw %.3f pit %.3f'%(math.atan2(A[0]-E[0],A[2]-E[2]),math.asin((A[1]-E[1])/20)),'at',p,'d1 %.0f'%math.dist(p,(1955,241,-1588)) if p else '',h,T(e),flush=True)
    if h=='run': e.save(W+'L2_%d_%d_%d_%d.State'%(d,n,-y,x)); pickle.dump(L,open('L2_%d_%d_%d_%d.p'%(d,n,-y,x),'wb'))
e.close()
