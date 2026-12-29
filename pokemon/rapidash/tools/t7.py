from drv import *
P1,P2,P3=0x6030,0x8d30,0xba30
tag,st,ka,kb,kr,Tm=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); d=D('t7'+tag,st,secs=100); d.lt=d.k-2
r=lambda: 'R' if d.k<kr else ''
while d.k<ka: d.step(r())
for i in range(3): d.step(('C_Right '+r()).strip())
while d.k<kb: d.step(r())
for i in range(3): d.step(('C_Right '+r()).strip())
while d.k<kb+16: d.step(r())
print(d.info())
w=hit(d,P2,Tm,run='',mx=72,tol=float(sys.argv[7]),late=60) if kr<=d.k else hit(d,P2,Tm,run='R',mx=72,tol=float(sys.argv[7]),late=60)
if w:
    d.save('C7'+tag)
    while d.k<400: d.step(r()); (d.k%10==0) and print(d.k,'%.3f %.2f'%(d.c['blk']+d.c['p'],d.c['lat']),d.E.round(),[round(q['pp']) for q in d.P if q['beh']==1])
    print(d.info()); print(d.ev[-8:]); d.e.shot(W_+'t7%s.png'%tag)
d.e.close()
