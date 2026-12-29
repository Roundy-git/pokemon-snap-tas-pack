from fast import *
if __name__=='__main__':
    sec,lift,needC,out,seed=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); random.seed(seed); t0=time.time(); best=[]; n=0
    while time.time()-t0<sec:
        # restart: pick best of random geometry, then hill climb
        pool=[]
        t1=time.time()
        while time.time()-t1<2.5:
            g=rnd(lift)
            if geo_ok(g):
                if needC:
                    m=aim(g); 
                    if abs((m[2][0]-g['yaw']+math.pi)%(2*math.pi)-math.pi)>.4: continue
                pool.append((fast(g)[1],n,g)); n+=1
        pool.sort(key=lambda x:-x[0]); 
        for f,_,g in pool[:3]:
            cur=f; nn=2500
            for i in range(nn):
                T_=25*(1-i/nn)+.5; h=mut(g,1-.85*i/nn); f=fast(h)[1]; n+=1
                if f>cur or random.random()<math.exp((f-cur)/T_): g,cur=h,f
            best.append((cur,n,g))
    best.sort(key=lambda x:-x[0]); print(n,[round(b[0]) for b in best[:12]]); pickle.dump(best,open(out,'wb'))
