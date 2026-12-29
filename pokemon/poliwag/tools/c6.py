from lib import *; import random
sys.argv,av=[sys.argv[0]],sys.argv
from win import bestT
k=int(av[1]);e=open_('c6%d'%k); t0=time.time(); random.seed(k*100+int(av[2])); n0=0
V=[(tt,n,x,y,rs) for tt in (1345,1346,1347) for n,y in ((2,60),(2,70),(3,50)) for x in (0,20,-20) for rs in range(1348,1376)]
random.shuffle(V)
for v in V:
    if time.time()-t0>85: break
    tt,n,x,y,rs=v; n0+=1
    e.load(W+'R1.State'); L=[]; thr=0; land=None; call=None
    def st(*a): e.step(*a); L.append(a)
    while T(e)<1405:
        t=T(e); b='R' if t>=rs else ''
        if t>=tt and not thr: thr=1; st((b+' B').strip(),x,y)
        elif t>=tt-n and not thr: st(b,x,y)
        else: st(b)
        if t<tt+38: continue
        it=items(e); m=mons(e); q=it[-1]['p'] if it else None
        if 0 in m and m[0]['at']>.3: call=(AN.get(m[0]['anim'],0),T(e),round(m[0]['x']),round(m[0]['z']),m[0]['yaw'],m[0]['at']); break
        if q and q[1]<=12.1 and not land: land=(T(e),round(q[0]),round(q[2]))
        if not 0 in m and land and T(e)>land[0]+3: break
    if call and call[0]=='a2':
        while T(e)<1399: st('R')
        m=mons(e); c=call; TL=round(T(e)-m[0]['at']/.4-3); ys=[m[0]['yaw'],m[4]['yaw'],m[5]['yaw'],1.5]
        b=bestT(TL,c[2],c[3],ys,Qs=(.399,.405,.411),Ts=(1534,1536))
        nm='D_%d_%d_%d_%d_%d'%v; e.save(W+nm+'.State'); pickle.dump((L,b,TL,c,ys),open(nm+'.p','wb'))
        print(nm,'land',land,'TL',TL,c[2:4],[round(a,2) for a in ys],'T',T(e),'p %.4f'%cart(e)['p'],'sim',[round(b[0])]+list(b[1:]),flush=True)
print(k,n0,'tries',round(time.time()-t0)); e.close()
