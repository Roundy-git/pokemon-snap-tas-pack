from ride import *
w=ldb(open('st/c0.wb','rb').read()); yb(.9,-1); z0=cpw(w); doact(z0,(2,0,0,0,0,0,0)); print(z0.c.m,z0.c.di,z0.c.turn)
z=cpw(z0); ms=[]
for i in range(30): wstep(z,0,-60 if i<20 else 0,70); ms.append((round(z.c.m,7),round(z.c.cosv,4),round(z.c.yaw,3),round(z.c.tsm,7)))
print(ms[::3])
for x in range(-80,81,20):
    z=cpw(z0); 
    for i in range(24): wstep(z,0,x,70)
    print(x,'%.8f'%z.c.m)
z=cpw(z0)
for i in range(24): wstep(z,0x10 if i in(3,4) else 0,-70,70)
print('%.8f'%z.c.m)
