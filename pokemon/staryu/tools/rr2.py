from bot import *
w=int(sys.argv[1]); e=Biz('rq%d'%w,secs=105); e.step(); t0=time.time(); Q=[(g,x) for g in (1,4,7,10,13) for x in (.674,.68,.668)][w::3]
for g,x in Q:
    if time.time()-t0>78: break
    e.load('/srv/bz/w/R_b3.State'); e.step(); y=[]
    for i in range(g): e.step()
    while True:
        q=e.w(e.w(0x80366BAC)); e.step('' if q==3 and e.rf(0x80366BA4)>x else 'R')
        if e.w(e.w(0x80366BAC))==4: break
    for i in range(8): e.step('R')
    for i in range(3): e.step('R'); y.append((star(e,1) or {}).get('yaw',0))
    c=st(e); print(g,x,'rate1 %.2f'%math.degrees(y[2]-y[1]),'T',c['T'],'m%.3f'%c['p'],'phi %.2f'%e.rf(0x802D2828),flush=True)
e.close()
