from c3 import *
G={1:(1050,-250,400),2:(890,1330,90)}
c=C3('k5',G); c.pair=True; c.load(pickle.load(open('i2.p','rb'))); p=P3(c); left_pair(c,p)
print(c.sn%16,view(c.e)[1:])
for i in range(8):
    p0=c.p(); T0=c.T(); L=[]
    for k in range(16): c.step(); L.append(c.e.w(0x80382BFC)); 
    print(c.T(),'dp %.5f'%(c.p()-p0),c.btn,L[0],L[-1],['%.2f'%v for v in view(c.e)[1:]],'R%.2f'%c.e.rf(0x80382CD0))
c.e.close()
