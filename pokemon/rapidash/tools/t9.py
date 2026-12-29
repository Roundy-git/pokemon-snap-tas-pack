from drv import *
tag,st,kr,kf,yw,pt=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:5]),*map(float,sys.argv[5:7]); d=D('t9'+tag,st,secs=100)
r=lambda: 'R' if d.k<kr else ''
while d.k<kf: d.steer(yw,pt,r(),mx=72,gain=400)
d.sx*=.3; d.sy*=.3
print(d.info(),[(int(a),p.astype(int).tolist()) for a,p in d.contacts(d.pred())[:3]])
for i in range(2): d.step(('A '+r()).strip())
while d.k<424: d.steer(-3.04,.13,r(),mx=60)
d.save('J'+tag)
while d.k<460: d.steer(-3.04,.13,'',mx=60)
print(d.info()); print(d.ev[-7:]); d.e.shot(W_+'t9%s.png'%tag); d.e.close()
