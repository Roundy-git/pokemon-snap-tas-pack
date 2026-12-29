from bot import *
w=int(sys.argv[1]); e=Biz('rr%d'%w,secs=112); e.step(); t0=time.time(); g=w
while time.time()-t0<92:
    e.load('/srv/bz/w/R_b3.State'); e.step(); n=0
    for i in range(g): e.step()
    y=[]
    while True:
        e.step('R'); b=e.w(e.w(0x80366BAC))
        if b==4: break
    for i in range(8): e.step('R')
    for i in range(3): e.step('R'); y.append((star(e,1) or {}).get('yaw',0))
    c=st(e); s3=star(e,3); print(g,'rate1 %.2f deg'%math.degrees(y[2]-y[1]),'T',c['T'],'m%.3f'%c['p'],'yaw1 %.2f'%y[2],'s3',round(s3['x']),round(s3['z']),'yaw3 %.2f'%s3['yaw'],flush=True); g+=3
e.close()
