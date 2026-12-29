from mg import *
import time,os
ND=14
Y0=0.
def unit(q,k,lo,hi): return lo+(hi-lo)*q[k]
def build(cfg,q):
    H=unit(q,0,HL[0],HL[1]); D=250+q[1]*250; h=math.sqrt(max(D*D-H*H,1)); eye=(0.,Y0+H+100,-h)
    my=unit(q,2,-math.pi,math.pi); tm=.7*int(q[3]*2.99); yaw=unit(q,4,-.5,.5); pit=unit(q,5,-.8,.8); main=('hit',tm,0.,Y0,0.,my)
    if cfg=='II':
        M=[main]
        for j in (0,1):
            k=6+4*j; az=unit(q,k,-math.pi,math.pi); r=20+q[k+1]*280; dy=unit(q,k+2,-60,60); hr=math.sqrt(max(r*r-dy*dy,1)); M.append(('pulse',unit(q,k+3,0,28),hr*math.sin(az),dy,hr*math.cos(az),az+math.pi))
        return eye,yaw,pit,M
    if cfg=='P':
        az=unit(q,6,-math.pi/2,math.pi/2); r=300+q[7]*300; dy=unit(q,8,-60,60); hr=math.sqrt(max(r*r-dy*dy,1)); x,z=hr*math.sin(az),hr*math.cos(az)
        w=math.atan2(eye[0]-x,eye[2]-z); t=unit(q,10,0,57); return eye,yaw,pit,[main,('pulse',t,x,Y0+dy,z,w),('pulse',t,x,Y0+dy+115,z,w)]
    az=unit(q,6,-math.pi,math.pi); r=20+q[7]*280; dy=unit(q,8,-60,60); hr=math.sqrt(max(r*r-dy*dy,1)); x,z=hr*math.sin(az),hr*math.cos(az); t=unit(q,10,0,28)
    f=('hit',tm,0.,Y0+115,0.,my); T3=('pulse',t,x,Y0+dy,z,az+math.pi+(q[9]-.5)*.6)
    return eye,yaw,pit,([main,f,T3] if cfg=='I' else [f,main,T3])
def ev(a): return score(*build(*a),want=0)[1]
def opt(cfg,seed,secs):
    rng=np.random.default_rng(seed); t0=time.time(); B=(-1,None); n=0
    while time.time()-t0<secs:
        Q=rng.random((300,ND)); s=np.array([ev((cfg,q)) for q in Q]); q=Q[s.argmax()]; v=s.max(); sg=.2
        for i in range(5000):
            sg=.25*.9988**i+.002; m=rng.random(ND)<.35; c=np.clip(q+rng.normal(size=ND)*sg*m,0,1); w=ev((cfg,c)); 
            if w>=v or rng.random()<math.exp((w-v)/(40*.9985**i+.01)): 
                q,v=c,w
                if v>B[0]: B=(v,c.copy())
        n+=1
    return B,n
if __name__=='__main__':
    terrain(False); cfg,seed,secs=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); HL=[float(v) for v in sys.argv[4].split(',')]
    (v,q),n=opt(cfg,seed,secs); a=build(cfg,q); print(cfg,HL,seed,'runs',n,score(*a),np.round(q,3).tolist(),flush=True); pickle.dump((v,q,a),open('b_%s_%d.p'%(cfg,seed),'wb'))
