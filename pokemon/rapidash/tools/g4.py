from drv import *
tag,st,ka,kr,ks=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); yw,pt=-2.84,float(sys.argv[6]); d=D('g4'+tag,st,secs=100)
r=lambda: 'R' if d.k<kr else ''
while d.k<ka: d.step(r())
for i in range(3): d.step(('C_Right '+r()).strip())
while d.k<ka+16: d.step(r())
while d.k<ks:
    d.steer(yw,pt,r(),mx=60,gain=400)
    if d.k%10==0: print(d.k,'%.3f %.2f'%(d.c['blk']+d.c['p'],d.c['lat']),[round(q['pp']) for q in d.P if q['beh']==1])
print(d.info()); d.save('T5'+tag); print([v for v in d.ev if v[0]>150 and v[1]!=1037704]); d.e.close()
