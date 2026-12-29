from ev import *
w=ldw('w_M1.p'); w.nrand=0
R=[r for s in (1,2,3,4) for r in pickle.load(open('an_M1_%d.p'%s,'rb'))]; R.sort(key=lambda r:-r[0])
for i in (8,9):
    r=R[i]; z=replay(w,r[1],r[2]); e=eye(z); s,m=scene(z); print(desc(z)); az=[math.atan2(v.x-e[0],v.z-e[2]) for v in z.v]; mid=az[0]+sum((a-az[0]+math.pi)%(2*math.pi)-math.pi for a in az)/3
    print('az',[round((a-mid+math.pi)%(2*math.pi)-math.pi,3) for a in az],'y',[round(v.y) for v in z.v],e)
    for dy in (-.3,-.15,0,.15,.3):
        for p in (-.3,-.2):
            f=fast(s,e,at_of(e,mid+dy,p),m); print(dy,p,f.total,sd(f))
    b=shot(z); print('aim',round((b[1]-mid+math.pi)%(2*math.pi)-math.pi,3),b[2],b[0])
