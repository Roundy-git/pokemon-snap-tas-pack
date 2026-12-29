from sr import *
w=ldw('w_M1.p'); w.nrand=0
O=pickle.load(open('fin_M1_3.p','rb')); z=replay(w,O[0][1],O[0][2]); e=eye(z)
v=z.v[0]; o=(C.c_float*12)()
for an,at in ((6,12.),(5,0.),(4,21.),(2,20.),(7,30.)):
    for d in (180,210,240,280,340,400):
        r=[]
        for k in range(0,24,2):
            v.an=an; v.at=at; v.x=e[0]+d*math.sin(-.9); v.z=e[2]+d*math.cos(-.9); v.y=e[1]-60; v.yaw=-.9+k*math.pi/12+7*math.pi
            for u in(1,2): z.v[u].an=an; z.v[u].at=at; z.v[u].x=v.x; z.v[u].z=v.z; z.v[u].y=v.y; z.v[u].yaw=v.yaw
            AL.guess(C.byref(z),o); z.v[1].x+=3000; z.v[2].x+=2500; s,m=scene(z); p0=math.atan2(v.y+30-e[1],d)
            r.append((round(o[7]),fast(s,e,at_of(e,-.9,p0),m).tot[0]))
        print(an,d,'ratio real/sprite',[round(b/a,2) for a,b in r],r[0],r[6])
