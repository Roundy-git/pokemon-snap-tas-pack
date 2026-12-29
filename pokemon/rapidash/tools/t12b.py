from drv import *
kc=int(sys.argv[1]); d=D('t12b'+sys.argv[1],'S0',secs=100); r='R'
rest=lambda: (lambda v: simthrow(d.E+.5*v,v,1,400)[-1][:3])(d.vel())
while d.k<kc:
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    else: d.step(r)
for i in range(3): d.step(('C_Left '+r).strip())
while d.k<kc+16: d.step(r)
d.save('Q%d'%kc); print(d.info())
for tg in eval(sys.argv[2]):
    d.load('Q%d'%kc); o=[]
    while d.k<74:
        d.steer(*tg,r,mx=60,gain=300)
        if d.k>=55 and d.k%1==0: q=rest(); o.append((d.k,round(d.aim[0],2),round(d.aim[1],2),round(q[0]),round(q[2])))
    print(tg,o)
d.e.close()
