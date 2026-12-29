from final3 import *
sp=getspot(5,.0814,0)
def f(a):
    lat,az3,dd,ph=a; e=rail(5,.08137,lat); dv=(sp[3]-sp[4])*(1-lat); Q=np.array((e[0],e[1]+100,e[2])); E=tuple(Q+dv); ms=[]
    for k in (1,2):
        az=ph+(k-1)*math.pi/9; x=E[0]+500*math.sin(az); z=E[2]+500*math.cos(az); ms.append((x,gnd(x,z)[1]-50,z,az+math.pi,0,50))
    x=Q[0]+dd*math.sin(az3); z=Q[2]+dd*math.cos(az3); ms.append((x,gnd(x,z)[1]+100,z,az3+math.pi,0,90)); b=max((best(E,ms,100,rng=np.random.default_rng(s),main=2) for s in (1,2)),key=lambda q:q[0]); return b[0],a,b[3][2][:,3].tolist(),round(math.hypot(x-E[0],z-E[2]))
if __name__=='__main__':
    for lat in (.1,.27,.48,.7):
        with mp.Pool(4) as p: r=p.map(f,[(lat,az,dd,ph) for az in (4.3,4.36,4.42,4.48,4.54,4.6) for dd in (505,530,560,600) for ph in (3.9,4.05,4.2,4.35,4.5,4.65,4.8)],4)
        for az in (4.3,4.36,4.42,4.48,4.54,4.6): b=max(x for x in r if x[1][1]==az); print(lat,az,round(b[0]),b[1][2:],b[2:],end=' | ')
        print(flush=True)
