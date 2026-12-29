from drv import *
P2=0x8d30
# h1.py tag krs Tm : front layout, hit p2 so it is released near Tm+128
tag,krs,Tm=sys.argv[1],eval(sys.argv[2]),int(sys.argv[3]); d=D('h1'+tag,'S0',secs=110); kc=52
while d.k<kc:
    if d.k<7: d.step('',0,60)
    elif d.k<9: d.step('A',0,0)
    elif d.k<12: d.step('C_Right R')
    else: d.step('R')
for i in range(3): d.step('C_Left R')
while d.k<100: d.step('R')
print(d.info()); d.save('Y0'+tag)
gp=0
for kr in krs:
    gp=kr
    d.load('Y0'+tag); d.lt=8; r=lambda: 'R' if 100+gp<=d.k<136 else ''
    while d.k<Tm+20:
        p=[q for q in d.P if q['o']&0xfffff==P2][0]; yw,pt,rr,w=solve_hit(d,(p['x'],p['y'],p['z'])); dy=yw-d.aim[0]; dp=pt-d.aim[1]
        if w>=Tm and abs(dy)<.02 and abs(dp)<.02: break
        d.steer(yw,pt,r(),mx=60,gain=300)
    print(kr,'throw k',d.k,'aim',d.aim,'closest %.0f at %d'%(rr,w),flush=True); d.sx*=.3; d.sy*=.3
    for i in range(2): d.step(('A '+r()).strip())
    d.sx=d.sy=0; d.save('Y%s%d'%(tag,kr))
    while d.k<Tm+8: d.step(r())
    print([v for v in d.ev if v[1]==P2],d.info(),flush=True)
d.e.close()
