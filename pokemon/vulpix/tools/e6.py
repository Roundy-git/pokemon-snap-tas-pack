from sr import *
w=ldw('w_M1.p'); w.nrand=0
O=pickle.load(open('fin_M1_3.p','rb')); O.sort(key=lambda o:o[0]-o[3]); z=replay(w,O[1][1],O[1][2]); e=eye(z); o=(C.c_float*12)(); v=z.v[2]; print(desc(z)); y0=v.yaw
for k in range(-6,7):
    zz=cpw(z); zz.v[2].yaw=y0+k*math.pi/24; AL.guess(C.byref(zz),o); s,m=scene(zz); a=math.atan2(v.x-e[0],v.z-e[2]); f=[fast(s,e,at_of(e,a+q,-.19+p),m).tot[2] for q in(-.1,0,.1) for p in (-.1,0,.1)]; print(k*7.5,round(o[9]),f)
print('alone')
for k in range(-6,7,2):
    zz=cpw(z); zz.v[2].yaw=y0+k*math.pi/24; zz.v[0].x+=3000; zz.v[1].x+=2500; s,m=scene(zz); a=math.atan2(v.x-e[0],v.z-e[2]); f=[(lambda r:(r.clr[2],r.tot[2]))(fast(s,e,at_of(e,a+q,-.19+p),m)) for q in(-.1,0,.1) for p in (-.1,0,.1)]; print(k*7.5,f)
s,m=scene(z); print(list(m.id)[:4],[v.st for v in z.v],s['seg'])
