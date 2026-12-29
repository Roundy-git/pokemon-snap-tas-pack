# biggest possible singer alone: any path place, singing frame, cart place, bob, aim; walking or turned to the cart
import sys; A_=list(sys.argv); sys.argv=['x','rec_b4.p','b4','0']
from j12 import *
L=pickle.load(open('/srv/jp/long.p','rb')); R=[r for r in L['s'] if r[0]>300][:400]
def run(a):
    sd,secs,turned=a; g=np.random.default_rng(sd); t0=time.time(); O=[]
    while time.time()-t0<secs:
        def f(x):
            i,t,p,dy,dp=x; r=R[int(i)%len(R)]; e=eyeT(p,4980); yaw=math.atan2(e[0]-r[1],e[2]-r[3]) if turned else r[4]
            s,m=compose('cave',4,[dict(id=39,anim=5,time=float(int(t)%320)/2,pos=tuple(r[1:4]),yaw=yaw,spec=12,pose=26)],e)
            y=math.atan2(r[1]-e[0],r[3]-e[2])+dy; q=fast(s,e,at_of(e,y,math.atan2(r[2]+35-e[1],math.hypot(r[1]-e[0],r[3]-e[2]))+dp),m); return q.clr[0] if q.framed else 0
        x=[int(g.integers(len(R))),int(g.integers(320)),g.uniform(.33,.47),0.,0.]; c=f(x); b=(c,x)
        for i in range(600):
            tt=5*(1-i/600)**2+.3; w=list(x); j=int(g.integers(5))
            if j<2: w[j]+=int(g.integers(-6,7)) if g.random()<.7 else int(g.integers(300))
            elif j==2: w[2]=min(max(w[2]+g.normal()*g.choice([.002,.02]),.3),.5)
            else: w[j]=min(max(w[j]+g.normal()*.02,-.06),.06)
            d=f(w)
            if d>=c or g.random()<math.exp((d-c)/tt): x,c=w,d
            if d>b[0]: b=(d,w)
        O.append((b[0],int(b[1][1])%320/2,round(b[1][2],3),[round(v) for v in R[int(b[1][0])%len(R)][1:4]]))
    return turned,O
if __name__=='__main__':
    with Pool(4) as P: X=P.map(run,[(i,38,i%2) for i in range(4)])
    for f in (0,1): o=sorted(sum([x[1] for x in X if x[0]==f],[]),reverse=True); print('turned' if f else 'walking',len(o),o[:7])
