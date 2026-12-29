from ai import *
K,PH=pickle.load(open('q6_0.p','rb'))
for j in (6,8):
    p=PH[j]
    print(K[j],struct.unpack('>6f',p[8:0x20]))
    for i in range(6):
        w=struct.unpack('>I5f',p[0x20+24*i:0x38+24*i]); print(i,w[0]>>19,(w[0]>>13)&63,w[0]&0x1fff,[round(x,2) for x in w[1:]])
    E,y,pt=look(p); s0=ki(0,struct.unpack('>f',p[0x24:0x28])[0]); print(p[:8].hex())
E,tm,tf=FR[3276]; E,y,pt=look(PH[8])
print(sc(E,y,pt,(-5280.6,-189.,-419.4,math.radians(238)),math.radians(261),ki(0,56.5),ki(2,24.8)))
