from ev import *
w=ldw('w_M1.p'); w.nrand=0
R=[r for s in (1,2,3,4) for r in pickle.load(open('an_M1_%d.p'%s,'rb'))]; R.sort(key=lambda r:-r[0])
r=R[8]; z=replay(w,r[1],r[2]); e=eye(z); v=z.v[2]; az=math.atan2(v.x-e[0],v.z-e[2]); d=math.hypot(v.x-e[0],v.z-e[2]); p0=math.atan2(v.y+30-e[1],d); z.v[0].x+=3000; z.v[1].x+=3000; s,m=scene(z); print('d',d,'p0',p0)
for nm,L in (('yaw',[(t,0) for t in np.arange(-.6,.61,.06)]),('pitch',[(0,t) for t in np.arange(-.5,.51,.05)])):
    print(nm,[(round(a+b,2),fast(s,e,at_of(e,az+a,p0+b),m).clr[2]) for a,b in L]); print([(round(a+b,2),fast(s,e,at_of(e,az+a,p0+b),m).total) for a,b in L])
