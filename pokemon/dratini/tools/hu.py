from dr import *; import multiprocessing as mp, random, time
L.con.argtypes=[ct.c_double]*3; L.fixy.argtypes=[ct.c_double]*2
DUR={0:130,1:70,2:162}; RT={0:.5,1:.65,2:.4}; PR=[0]*20+[1]*30+[2]*50
def near(a,t): return min(range(RG[a][0],RG[a][1]+1),key=lambda i:abs(KEY[i][1]-t))
def go(a):
    p,lat,secs=a; rnd=random.Random(int(p*1e5)+int(lat*10)); t0=time.time()
    L.con(0,0,503); L.fixy(math.radians(238),-1)
    L.bounds(D_(np.array([p-.0001,lat-.001,-3]+[0]*6,'f8')),D_(np.array([p+.0001,lat,3]+[0]*6,'f8')),-189); o=np.zeros((500,16)); i=near(0,55.5); n=L.search(7,12,i,i,RG[2][0],RG[2][1],2500,D_(o),500); o=o[:n]; o=o[np.argmax(o[:,12])]; best=o[12]
    M=(o[5],o[6]); E=eye(p,lat); y0,p0=o[3],o[4]; R=[]
    while time.time()-t0<secs:
        # random moment in the cycle of the fixed one
        cyc=[];an=rnd.choice(PR); hid=rnd.randrange(60,240)
        w=150+128; 
        if rnd.random()>128/278.: R.append((0,0,0)); continue
        an=rnd.choices([0,1,2],[.2*130,.3*70,.5*162])[0]; t=rnd.random()*DUR[an]*RT[an]; fy=rnd.random()*6.2832; j=near(an,t)
        D=(M[0]+rnd.gauss(0,15),-189.,M[1]+rnd.gauss(0,15),rnd.random()*6.2832); s0=near(0,rnd.choice([54.5,55.,55.5,56.,56.5]))
        b=[]
        dy=math.atan2(D[0]-E[0],D[2]-E[2])
        for s in(-1,1):
          for q in(.12,.16,.2,.24,.28):
            for pt in(-.05,.0,.05,.12): b.append((sc(E,dy+s*q,pt,D,fy,s0,j)[0],dy+s*q,pt))
        v,y,q=max(b); n_=sc(E,y+rnd.gauss(0,.01),q+rnd.gauss(0,.01),D,fy,s0,j); R.append((v,n_[1],1))
    return a,best,M,R
if __name__=='__main__':
    J=[(p,1.,50) for p in(.063,.07,.075,.08,.086,.092,.1)]+[(.063,.5,50)]
    for (p,lat,_),best,M,R in mp.Pool(4).map(go,J,chunksize=1):
        n=len(R); print(p,lat,'dist',round(math.dist(eye(p,lat)[::2],FXP[::2])),'best',round(best),'M',[round(m) for m in M],n,'P(perfect-ish aim)>=4740 %.3f >=4780 %.3f | noisy >=4700 %.3f >=4740 %.3f >=4750 %.3f >=4780 %.3f'%(*[sum(r[0]>=k-5 for r in R)/n for k in(4740,4780)],*[sum(r[1]>=k-.5 for r in R)/n for k in(4700,4740,4750,4780)]),flush=True)
