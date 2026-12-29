from bot import *
w=int(sys.argv[1]); e=Biz('rq%d'%w,secs=112); e.step(); t0=time.time(); K=int(sys.argv[2]); xs=[float(v) for v in sys.argv[3].split(',')]; Q=[(g,x) for g in (1,4,7,10,13,16,19) for x in xs][w::3]
for g,x in Q:
    if time.time()-t0>85: break
    e.load('/srv/bz/w/R_b3.State'); e.step(); y=[]; k=-1
    for i in range(g): e.step()
    while True:
        bl=e.w(e.w(0x80366BAC)); m=e.rf(0x80366BA4)
        if bl==4: break
        if bl==3 and m>x: k+=1; e.step('C_Left' if k in (0,17+K) else '')
        else: e.step('R')
    for i in range(8): e.step('R')
    for i in range(3): e.step('R'); y.append((star(e,1) or {}).get('yaw',0))
    c=st(e); print(K,g,x,'rate1 %.2f'%math.degrees(y[2]-y[1]),'T',c['T'],'m%.3f lat%.3f'%(c['p'],c['lat']),'phi %.2f'%e.rf(0x802D2828),flush=True)
e.close()
