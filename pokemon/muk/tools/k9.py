from p4 import *
G={1:(930,-220,260)}
c=C3('k9',G); c.pair=True; c.load(pickle.load(open('u1.p','rb')))
for i in range(6):
    p0=c.p(); L=[]; q=p0
    for k in range(16): c.step(); L.append('%d'%round((c.p()-q)*1e5)); q=c.p()
    print(c.T(),'dp %.5f'%(c.p()-p0),c.btn,c.e.w(0x80382BFC),['%.2f'%v for v in view(c.e)[1:]],'R%.2f'%c.e.rf(0x80382CD0),'cd4 %.2f'%c.e.rf(0x80382CD4),' '.join(L))
c.load(pickle.load(open('u1.p','rb')))
# other pair 2<->3
for i in range(5):
    p0=c.p(); L=[]; q=p0; idx=c.e.w(0x80382BFC); b={0:'C_Right',1:'C_Right',2:'C_Right',3:'C_Left'}[idx]
    for k in range(17): c.step(b if k<2 else '',raw=True); L.append('%d'%round((c.p()-q)*1e5)); q=c.p()
    print(c.T(),'dp %.5f'%(c.p()-p0),b,c.e.w(0x80382BFC),['%.2f'%v for v in view(c.e)[1:]],'R%.2f'%c.e.rf(0x80382CD0),' '.join(L))
c.e.close()
