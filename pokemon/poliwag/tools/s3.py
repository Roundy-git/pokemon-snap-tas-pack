from lib import *
k=int(sys.argv[1]); e=open_('s3%d'%k); t0=time.time()
if k==0:
    e.load(W+'L1_42_16_-30.State')
    for i in range(172):
        if i%15==0: print(desc(e)[:260],flush=True)
        if i==150: e.save(W+'k2.State'); e.shot(W+'k2.png')
        e.step()
else:
    while not os.path.exists(W+'k2.State') or time.time()-os.path.getmtime(W+'k2.State')<3: time.sleep(1)
G=[(n,x) for n in (0,5,9,13) for x in (0,-40,40)]
G=[g for i,g in enumerate(G) if i%3==k]
for n,x in G:
    e.load(W+'k2.State'); e.step()
    for i in range(12): e.step('',x if i<8 else 0,70 if i<n else 0)
    e.step('B'); T0=None; h=None
    for i in range(70):
        e.step()
        if i==1: T0=T(e); cc=cart(e); A,E=cc['at'],cc['eye']
        if i>25 and AN.get(mons(e)[1]['anim'])=='run': h=T(e); break
    it=items(e); p=[round(v) for v in it[-1]['p']] if it else None
    print(n,x,'thr',T0,'yaw %.3f pit %.3f'%(math.atan2(A[0]-E[0],A[2]-E[2]),math.asin((A[1]-E[1])/20)),'at',p,'d1 %.0f'%math.dist(p,(1955,241,-1588)) if p else '','hit',h,flush=True)
e.close()
