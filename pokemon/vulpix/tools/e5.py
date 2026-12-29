from sr import *
w=ldw('w_M1.p'); w.nrand=0
O=pickle.load(open('fin_M1_3.p','rb')); O.sort(key=lambda o:o[0]-o[3]); z=replay(w,O[0][1],O[0][2]); e=eye(z)
z.v[1].x+=3000; z.v[2].x+=2500; v=z.v[0]; o=(C.c_float*12)()
for an,at in ((6,12.),(5,0.),(4,21.),(2,20.),(7,30.)):
    for d in (210,340):
        r=[]
        for k in range(0,24,3):
            v.an=an; v.at=at; v.x=e[0]+d*math.sin(-.9); v.z=e[2]+d*math.cos(-.9); v.yaw=-.9+k*math.pi/12+7; s,m=scene(z); 
            best=max((fast(s,e,at_of(e,-.9+a,math.atan2(v.y+30-e[1],d)+p),m).clr[0],a,p) for a in(-.12,0,.12) for p in (-.12,0,.12))
            # sprite count
            c=0
            zz=cpw(z); zz.v[1].x=zz.v[2].x=v.x; zz.v[1].z=zz.v[2].z=v.z; zz.v[1].yaw=zz.v[2].yaw=v.yaw; zz.v[1].an=zz.v[2].an=an; zz.v[1].at=zz.v[2].at=at; zz.v[1].y=zz.v[2].y=v.y
            AL.guess(C.byref(zz),o); r.append((best[0],round(o[7])))
        print(an,at,d,r)
