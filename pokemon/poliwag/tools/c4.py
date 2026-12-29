from lib import *
k=int(sys.argv[1]);e=open_('c4%d'%k)
G=[(tt,n,x) for tt in (1350,1352,1354) for n,x in ((0,0),(4,0),(8,0),(6,30))]
for tt,n,x in G[k::3]:
    e.load(W+'R1.State'); L=[]
    def st(*a): e.step(*a); L.append(a)
    while T(e)<1398:
        t=T(e)
        b='R' if t>=1376 else ''
        if t>=tt and not any('B' in a[0] for a in L): st('B',x if n else 0,70 if n else 0); c=cart(e); A,E=c['at'],c['eye']
        elif t>=tt-n and t<tt: st('',x,70)
        else: st(b)
        it=items(e); q=it[-1] if it else None
        if q and q['p'][1]<=12.5: break
        p=q and [round(v) for v in q['p']]
    c=cart(e); print(tt,n,x,'thr pit %.3f yaw %.3f p %.3f'%(math.asin((A[1]-E[1])/20),math.atan2(A[0]-E[0],A[2]-E[2]),c['p']),'prev',p,'land',T(e),[round(v) for v in items(e)[-1]['p']],flush=True)
e.close()
