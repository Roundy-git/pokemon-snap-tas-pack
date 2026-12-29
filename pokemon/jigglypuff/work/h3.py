# largest singer: any path place, any singing frame, walking direction or turned to the cart
from h2 import *
def one(a):
    t,=a; o=[]; e0=eyeT(.405,4980); R=[r for r in L['s'] if r[0]>300][:160:6]
    for i,r in enumerate(R):
        for f in (0,1):
            for p in (.40,.415):
                e=eyeT(p,4980); yaw=math.atan2(e[0]-r[1],e[2]-r[3]) if f else r[4]
                s,m=compose('cave',4,[dict(id=39,anim=5,time=t,pos=tuple(r[1:4]),yaw=yaw,spec=12,pose=26)],e); q=fast(s,e,(r[1],r[2]+35,r[3]),m); o.append((q.tot[0],t,f,p,round(r[2]),round(r[1])))
    return o
if __name__=='__main__':
    with Pool(4) as P: O=sum(P.map(one,[(float(t),) for t in range(0,160,2)]),[])
    O.sort(reverse=True); 
    for f in (0,1): print([o for o in O if o[2]==f][:7])
