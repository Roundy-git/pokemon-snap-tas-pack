from thr import *
w=int(sys.argv[1]); nr=int(sys.argv[2]); r=Thr('l%d'%w,110); r.load('/srv/bz/w/R43D_5_0.State'); s0=r.steps()
while r.steps()-s0<20: r.step('R')
r.step('C_Right'); 
while r.steps()-s0<60: r.step()
for i in range(nr): r.step('R')
print(nr,'after R step',r.steps()-s0,'%.4f'%cart(r.e)[0])
for t in (150,200,215):
    while r.steps()-s0<t: r.step()
    print(nr,t,'%.4f'%cart(r.e)[0],[round(v,2) for v in r.view()[:2]])
r.save('/srv/bz/w/T%d.State'%nr)
y0,p0,_=r.view(); r.move(200,0); y1,p1,_=r.view(); r.move(0,-200); r.step(); y2,p2,_=r.view(); print('200x ->',y1-y0,'-200y ->',p2-p1)
while r.steps()-s0<366:
    r.step()
    if (r.steps()-s0)%25==0:
        a=r.abc(); y,p,E=r.view(); print(nr,r.steps()-s0,'%.4f'%cart(r.e)[0],{k:'az %.2f el %.2f d %d'%(math.atan2(v['p'][0]-E[0],v['p'][2]-E[2]),math.asin((v['p'][1]-E[1])/math.dist(v['p'],E)),math.dist(v['p'],E)) for k,v in a.items()},flush=True)
r.e.close()
