import sys,random
exec(open('/tmp/m/gc3.py').read().split('def job')[0].replace('libgmsv.so','libgx%s.so'%('A' if 'A' in sys.argv else '3')))
R=pickle.load(open('gc3.p','rb')); G4=[(x,z) for x in range(1130,1541,40) for z in range(3340,3741,40) if ing(3,x,z)]
wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
LO,HI=(float(v) for v in sys.argv[1:3]); NS=int(sys.argv[3])
def f4(j):
    k,s=j; p,dy,_,_,_,_,V,M=R[k]; rn=random.Random(77*k+s); best=(-1e9,None)
    A=[v for v in V[0] if v[0]>.6]; B=[v for v in V[1] if v[0]>.6]; q=np.zeros(21); q[0]=fidx(p); q[2]=dy; E=eye(q)
    C=[(0,0,x,z,math.atan2(x-500-E[0],z-4000-E[2])) for x,z in G4]
    Q=[(x,z,math.atan2(x-500-E[0],z-4000-E[2]),math.hypot(x-500-E[0],z-4000-E[2])) for x,z in G3 if ing(2,x,z)]; Q=[m for m in Q if m[3]>250]
    for n in range(4000):
        m=rn.choice(Q); gs={2:(m[0],m[1],m[2]+math.pi+rn.uniform(-.2,.2),4*36+rn.randint(24,33))}
        for i,W in((0,A),(1,B),(3,C)):
            if W:
                b=rn.choice(W)
                if abs(wr(m[2]-b[4]))<.36: gs[i]=(b[2],b[3],rn.random()*6.28,rn.randrange(72))
        if len(gs)<2: continue
        q=init(p,gs,2); q[2]=dy; q[3]+=rn.uniform(-.1,.1); E=eye(q); q[4]=math.atan2(620+rn.uniform(100,450)-E[1],m[3]); v=score(2,q)[0]
        if v>best[0]: best=(v,q)
    if best[1] is None: return None
    q=best[1]; use=sum(1<<i for i in range(4) if q[8+4*i]>=0); L.setlim(1e-6,15.); v,x,q=anneal(2,use,fidx(p-.01),fidx(p+.01),9000,s+1,q)
    return x,v,k,q
if __name__=='__main__':
    t=time.time(); K=[k for k in range(len(R)) if LO<=R[k][0]<=HI and R[k][1]==-20]
    with Pool(4) as o: O=[x for x in o.map(f4,[(k,s) for k in K for s in range(NS)],chunksize=1) if x]
    pickle.dump(O,open('g6.p','wb'))
    for k in K:
        v=[o for o in O if o[2]==k and o[1]>0]
        if v: print(R[k][0],sorted([o[0] for o in v])); b=max(v,key=lambda o:o[1]); show(b[0],2,b[3])
    print(time.time()-t)
