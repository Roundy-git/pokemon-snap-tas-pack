exec(open('/tmp/m/g9.py').read().split('\nif __name__')[0])
def run(J):
    with Pool(4) as o: return o.map(h,J,chunksize=4)
def fy(x,z,p): E=RAIL[int(fidx(p))]; return math.atan2(E[0]-(x-500),E[2]-(z-4000))
if __name__=='__main__':
    t0=time.time(); G1=(870,-231,5.12,5); G2=(865,1350,5.09,5)
    GX=(-360,-300,-240,-180,-120); GZ=(2860,2890,2920,2950,2980,3010); part=sys.argv[4]
    if part=='g3': J=[((x,z),[G1,G2,(x,z,fy(x,z,p))],p,t,1) for z in GZ for x in GX if ing(2,x,z) for p in(1.325,1.34,1.355) for t in(29,31)]
    else: J=[(('G2',x,z),[G1,(x,z,2.,5),(-250,2890,fy(-250,2890,p))],p,31,s) for z in(1300,1380,1460,1540,1620) for x in(740,800,860,920,980) for p in(1.335,1.35) for s in(1,)]+[(('G1',x,z),[(x,z,2.,5),(780,1500,2.,5),(-250,2890,fy(-250,2890,p))],p,31,1) for z in(-700,-500,-300,-100,100) for x in(740,900,1060,1220,1380) for p in(1.335,1.35)]
    O=run(J); B={}
    for o in O:
        k=o[2][0]; B.setdefault(k,[]).append(o)
    ks=list(B); T=[max(B[k],key=lambda z:z[1]) for k in ks]; R=ver.oracle.prun([ver.rec(o[3]) for o in T]); D={k:r['score'] for k,r in zip(ks,R)}
    if part=='g3':
        print('G3 spot (rows z, cols x)',GX)
        for z in GZ: print(z,[D.get((x,z)) for x in GX])
    else:
        for g,X,Z in(('G2',(740,800,860,920,980),(1300,1380,1460,1540,1620)),('G1',(740,900,1060,1220,1380),(-700,-500,-300,-100,100))):
            print(g,X)
            for z in Z: print(z,[D.get((g,x,z)) for x in X])
    print(time.time()-t0)
