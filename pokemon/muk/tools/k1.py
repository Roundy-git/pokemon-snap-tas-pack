from c3 import *
t=time.time(); G={1:(1050,-250,200),2:(890,1340,85)}
c=C3('k1',G); c.load(pickle.load(open(sys.argv[1]+'.p','rb'))); p=P3(c); 
while c.sn%16: c.step()
print(info(c,p),view(c.e)[1:],c.sn//16%2)
while abs(view(c.e)[1])>.1: p.turn(0)
print('dir',view(c.e)[1:],c.sn//16%2); 
if c.sn//16%2==1:   # next would be C_Right: turn once more to the left instead
    c.step('C_Left',raw=True); c.step('C_Left',raw=True)
    for i in range(14): c.step('',raw=True)
print('dir',view(c.e)[1:],info(c,p),flush=True)
turn_to(c,p,1.6); r=shoot(c,p,1,verbose=1); print(r)
while c.T()<(r or 0)+20 and time.time()-t<80:
    if c.sn%16==0: p.turn(p.plan()[0][0])
    else: c.step()
print(c.ev[-6:],info(c,p),time.time()-t); pickle.dump(c.save('end'),open('k1.p','wb')); c.e.close()
