from fin import *
if __name__=='__main__':
    G=[(980,-250,0,5),(835,1400,0,5)]; Y=[k*math.pi/6 for k in range(12)]; Z=(2840,2880,2920,2960,3000); K=[(x,z,y) for z in Z for x in(-130,) for y in Y]; J=[(G+[(x,z,y,0)],80,1.32,1.40,1) for x,z,y in K]
    with Pool(3) as p: O=p.map(h,J,chunksize=2)
    _,_,_,d=pickle.load(open('g3tab.p','rb')); d.update({k:o[0] for k,o in zip(K,O)}); X=(-400,-300,-200,-130); pickle.dump((X,Z,Y,d),open('f3.p','wb'))
    for z in Z: print(z,[int(d[(-130,z,y)]) for y in Y])
