from p4 import *
G={1:(930,-220,260)}
c=C3('k10',G); c.pair=True; c.load(pickle.load(open('u1.p','rb'))); p=P4(c)
for i in range(14):
    p0=c.p(); T0=c.T(); s=c.e.w(SEED); r=i//2%2; p.turn(r); print(c.T()-T0,'dp %.5f'%(c.p()-p0),c.e.w(0x80382BFC),['%.2f'%v for v in view(c.e)[1:]],'r',r,'draws',draws(s,c.e.w(SEED)))
c.e.close()
