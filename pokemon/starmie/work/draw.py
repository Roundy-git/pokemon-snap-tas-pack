from real import *
EY=np.load('EY.npy'); E0=EY[np.linalg.norm(EY-np.array([11390,-7090,19609.]),axis=1)<75]
def near(a,k): t=(k*.8)%80; return (a,float(round(t/4)*4%80))
def work(a):
    seed,secs=a; g=np.random.default_rng(seed); t0=time.time(); out=[]
    while time.time()-t0<secs:
        y0=g.uniform(0,2*np.pi,3); rt=np.radians(g.uniform(2,4,3)); an=g.integers(0,2,3); best=(0,)
        # facing test first: S3 must face within 15 deg (main), choose steps where it does
        c=[]
        for k in range(186,202):
            for ey in E0[::1]:
                e=ey-OFF6; q=PT[3][k]-OFF6; d=(y0[2]+rt[2]*k-np.arctan2(e[0]-q[0],e[2]-q[2])+np.pi)%(2*np.pi)-np.pi
                if abs(d)<np.radians(14.5): c.append((k,ey))
        if not c: out.append((0,)); continue
        for _ in range(45):
            k,ey=c[g.integers(len(c))]; g23=int(g.integers(3,15)); g12=max(121-g23,int(g.integers(106,121))); S=[k+g23+g12,k+g23,k]
            e=ey-OFF6; (s,m),o=scene(e,S,[near(int(an[i]),S[i]) for i in range(3)],[y0[i]+rt[i]*S[i] for i in range(3)])
            C=[angles(e,x) for x in centres(s)]
            for w in(.2,.4,.6):
                for v in(-.05,0,.05):
                    dd=((C[1][0]-C[0][0]+np.pi)%(2*np.pi)-np.pi); y,p=C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v
                    q=fast(s,e,at_of(e,y,p),m).total
                    if q>best[0]: best=(q,S,ey,(y,p),(y0,rt,an))
        if best[0]>4700:
            _,S,ey,ap,_x=best; e=ey-OFF6; (s,m),o=scene(e,S,[near(int(an[i]),S[i]) for i in range(3)],[y0[i]+rt[i]*S[i] for i in range(3)]); z=best_aim(s,m,e,seeds=[ap]); 
            if z[0]>best[0]: best=(z[0],S,ey,z[1:],_x)
        out.append(best)
    return out
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p: R=sum(p.map(work,[(i,80) for i in range(4)]),[])
    v=np.array([r[0] for r in R]); print(len(E0),len(v),'main can face:',(v>0).mean(),'quantiles 50/90/99/max',np.percentile(v,[50,90,99,100]),[(t,int((v>=t).sum())) for t in(5030,5060,5100,5130,5150)])
    pickle.dump(R,open('draw.p','wb'))
    for r in sorted(R,key=lambda r:-r[0])[:5]: print(r[0],r[1],r[2].round(),[round(float(x),3) for x in r[3]])
