from jp import *
g=JG('k4',60); g.load('m4580')
while g.T()<4970: g.step('Z' if g.T()>4900 else '')
g.save('yk')
for wt in range(6,20):
    g.load('yk')
    for _ in range(wt): g.step('Z')
    T0=g.T(); g.step('A Z'); 
    for _ in range(8): g.step('Z')
    b=bytes(g.e.rd(0x800B0598,0x3a0)); print(T0,wt,[round(struct.unpack('>f',b[0x24+24*i:0x28+24*i])[0],1) for i in range(3)],np.round(struct.unpack('>3f',b[8:20]),2))
g.e.close()
