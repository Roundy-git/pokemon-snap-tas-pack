from final3b import *
sp=getspot(5,.0814,0)
def synth(lat,ph,az3,dd,y1,t1,y2,t2,t3=88):
    e=rail(5,.08137,lat); ep=rail(5,.08137-.0009,lat); dv=(sp[3]-sp[4])*(1-lat); E=np.array(e)+dv; E1=(E[0],E[1]+100,E[2]); ms=[]
    for k,y,t in ((1,y1,t1),(2,y2,t2)):
        az=ph+(k-1)*math.pi/9; a2=az+math.radians(4); g=gnd(ep[0]+500*math.sin(a2),ep[2]+500*math.cos(a2))[1]; x=E[0]+500*math.sin(az); z=E[2]+500*math.cos(az); ms.append((x,g-50,z,y,0,t))
    x=e[0]+dd*math.sin(az3); z=e[2]+dd*math.cos(az3); ms.append((x,gnd(x,z)[1]+100,z,az3+math.pi,0,t3)); return E1,ms
def f(a):
    lat,ph,az3,dd=a; rng=np.random.default_rng(int(ph*100)); B=None
    for q in range(16):
        y1,y2=rng.uniform(0,2*math.pi,2); t1,t2=(rng.choice([24,30,36,42,48,54]),rng.uniform(14,60)) ; E,ms=synth(lat,ph,az3,dd,y1,t1,y2,t2)
        b=best(E,ms,22,rng=np.random.default_rng(q),main=2)
        if B is None or b[0]>B[0]: B=(b[0],a,(round(y1,2),t1,round(y2,2),round(t2)),b[3][2][:,3].tolist(),round(math.hypot(ms[2][0]-E[0],ms[2][2]-E[2])))
    return B
if __name__=='__main__':
    e=rail(5,.08137,.485); print('Q',e,'dv',(sp[3]-sp[4])*.515)
    for f_ in ('J_P3z1_500.p','J_P3z2_500.p'):
        for x in pickle.load(open(f_,'rb'))[:12]: s=x[14][2]; print(round(math.atan2(s[0]-e[0],s[2]-e[2])%6.283,2),round(math.hypot(s[0]-e[0],s[2]-e[2])),end='; ')
    print()
    for lat in map(float,sys.argv[1].split(',')):
        with mp.Pool(4) as p: r=p.map(f,[(lat,ph,az,dd) for ph in (3.98,4.12,4.26,4.33,4.4,4.47,4.54,4.61,4.68) for az in (4.45,4.55,4.65,4.75) for dd in (505,540)],2)
        for ph in sorted({x[1][1] for x in r}): b=max((x for x in r if x[1][1]==ph),key=lambda x:x[0]); print(lat,ph,round(b[0]),b[1][2:],b[2:],flush=True)
