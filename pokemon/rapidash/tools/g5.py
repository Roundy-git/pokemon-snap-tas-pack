from drv import *
tag,st,kr=sys.argv[1],sys.argv[2],int(sys.argv[3]); d=D('t9m'+tag,st,secs=110); r=lambda: 'R' if d.k<kr else ''
for n,(kf,yw,pt) in enumerate(eval(sys.argv[4])):
    d.load(st)
    while d.k<kf: d.steer(yw,pt,r(),mx=78,gain=600)
    d.sx*=.3; d.sy*=.3; a=d.aim; C=[int(c[0]) for c in d.contacts(d.pred())[:3]]
    for i in range(2): d.step(('A '+r()).strip())
    d.save('U%s%d'%(tag,n)); g={}
    while d.k<429:
        d.steer(-3.1,.115,r(),mx=60)
        if d.k>=428: break
    for v in d.ev:
        if v[0]>=395 and v[2]=='3810': g[hex(v[1])]=(v[0],v[3],v[4])
    print(tag,n,kf,'aim %.3f %.3f'%a,C,g,flush=True)
d.e.close()
