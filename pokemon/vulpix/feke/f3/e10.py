from sr import *
# frame size: one at centre height, second shifted; where does clr of a mon drop to half
w=ldw('w_M1.p'); w.nrand=0
O=pickle.load(open('fin_M1_3.p','rb')); z=replay(w,O[0][1],O[0][2]); e=eye(z); v=z.v[0]; z.v[1].x+=3000; z.v[2].x+=2500; v.an=2; v.at=20.; d=340; v.x=e[0]+d*math.sin(-.9); v.z=e[2]+d*math.cos(-.9); v.y=e[1]+40; v.yaw=0; s,m=scene(z); p0=math.atan2(v.y+30-e[1],d)
print('yaw',[(round(a,2),fast(s,e,at_of(e,-.9+a,p0),m).clr[0]) for a in np.arange(-.6,.61,.06)]); print('pit',[(round(a,2),fast(s,e,at_of(e,-.9,p0+a),m).clr[0]) for a in np.arange(-.6,.61,.06)])
