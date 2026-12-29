from fin import *
if __name__=='__main__':
    B=[(960,-300,0,5),(835,1420,0,5),(-187,2948,6.28,0)]; K=[]; J=[]; d2=math.pi/180
    for z in range(1320,1521,40):
        for x in range(760,921,40):
            for s in(1,2): K.append(('G2',z,x)); J.append(([B[0],(x,z,0,5),B[2]],80,1.33,1.40,s))
    for z in range(-550,1,110):
        for x in range(750,1201,90): K.append(('G1',z,x)); J.append(([(x,z,0,5),B[1],B[2]],80,1.33,1.40,1))
    for z in(2930,2960,2990):
        for x in(-240,-200,-160,-120):
            for y in(-60,-30,0,30): K.append(('G3 z%d'%z,y,x)); J.append(([B[0],B[1],(x,z,y*d2,0)],80,1.33,1.40,1))
    with Pool(4) as p: O=p.map(h,J,chunksize=2)
    D={}
    for k,o in zip(K,O): D.setdefault(k[0],{}); D[k[0]][k[1:]]=max(o[0],D[k[0]].get(k[1:],0))
    for g,d in D.items():
        X=sorted({k[1] for k in d}); print(g,X)
        for z in sorted({k[0] for k in d}): print('  ',z,[int(d[(z,x)]) for x in X])
