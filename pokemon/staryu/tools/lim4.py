from final3b import *
import final1
def synth(bk,sp,lat,ph,az3,dd,y1,t1,y2,t2,t3=88):
    m=sp[0]; jl=lat if sp[1] else 1-lat; e=rail(bk,m,lat); ep=rail(bk,m-.0009,lat); E=np.array(e)+(sp[3]-sp[4])*jl; E1=(E[0],E[1]+100,E[2]); ms=[]
    for k,y,t in ((1,y1,t1),(2,y2,t2)):
        az=ph+(k-1)*math.pi/9; a2=az+math.radians(4); g=gnd(ep[0]+500*math.sin(a2),ep[2]+500*math.cos(a2))[1]; x=E[0]+500*math.sin(az); z=E[2]+500*math.cos(az); ms.append((x,g-50,z,y,0,t))
    x=e[0]+dd*math.sin(az3); z=e[2]+dd*math.cos(az3); ms.append((x,gnd(x,z)[1]+100,z,az3+math.pi,0,t3)); return E1,ms
def f(a):
    bk,sp,lat,ph,az3,dd=a; rng=np.random.default_rng(int(ph*100)%997); B=None
    for q in range(6):
        y1,y2=rng.uniform(0,2*math.pi,2); t1,t2=rng.uniform(20,32,2) ; E,ms=synth(bk,sp,lat,ph,az3,dd,y1,t1,y2,t2)
        if not all(map(lambda s:math.isfinite(s[1]),ms)): return (0,a,0,0,0)
        b=best(E,ms,14,rng=np.random.default_rng(q),main=2)
        if B is None or b[0]>B[0]: B=(b[0],a,(round(y1,2),round(t1),round(y2,2),round(t2)),b[3][2][:,3].tolist(),round(math.hypot(ms[2][0]-E[0],ms[2][2]-E[2])))
    return B
if __name__=='__main__':
    for bk in (4,5):
        for sp in SPOTS[bk]:
            J=np.linalg.norm(sp[3]-sp[4])
            if J<200 or bk+sp[0]<4.6: continue
            d=sp[3]-sp[4]; A=math.atan2(d[0],d[2]); L=[]
            for lat in (.15,.5,.85):
                back=np.array(rail(bk,sp[0]-.03,lat))-rail(bk,sp[0],lat); bz=math.atan2(back[0],back[2])
                L+=[(bk,sp,lat,A+dp,bz+da,dd) for dp in (-.7,-.45,-.3,-.15,0,.2) for da in (-.1,.1) for dd in (510,570)]
            with mp.Pool(4) as p: r=p.map(f,L,2)
            r.sort(key=lambda x:-x[0]); b=r[0]; print(bk,round(sp[0],4),'line',sp[1],'J%.0f'%J,'jump az %.2f back az %.2f'%(A,bz),[(round(x[0]),x[1][2],round(x[1][3]-A,2),x[1][5]) for x in r[:4]],b[3:],flush=True)
