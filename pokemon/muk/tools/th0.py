from ctl import *
c=Ctl('th0','/srv/bz/w/n200.State',{}); e=c.e
def items():
    o=e.w(0x8004A9E8+4*LK); r=[]
    while o:
        d=e.w(o+0x48); r.append((o,e.w(o)&0xffff,[round(e.rf(d+0x1c+4*i),1) for i in range(3)])); o=e.w(o+4)
    return r
def view():
    k=e.w(0x80382C30); v=[e.rf(k+0x3c+4*i) for i in range(6)]; d=[v[i+3]-v[i] for i in range(3)]; return [round(x,1) for x in v[:3]],round(math.atan2(d[0],d[2]),4),round(math.asin(max(-1,min(1,d[1]/20))),4)
while c.T()<310: c.step()
print(c.T(),view())
for i in range(3): c.step('C_Left')
for i in range(40):
    c.step()
    if i%4==0: print(c.T(),view(),'%.5f'%c.p())
for i in range(40):
    c.step('',0,-60)
    if i%8==0: print('down',c.T(),view())
for i in range(20):
    c.step('',40,0)
    if i%5==0: print('x40',c.T(),view())
for i in range(3): c.step()
print(view()); S=c.save('aim')
base={k:len([1 for _ in range(1)]) for k in range(1)}
heads=lambda:[e.w(0x8004A9E8+4*k) for k in range(12)]
h0=heads(); c.step('B'); c.step('B'); 
for i in range(8): c.step()
h1=heads(); print([k for k in range(12) if h0[k]!=h1[k]],[hex(x) for x in h1])
c.e.shot('/srv/bz/w/th0.png'); e.close()
