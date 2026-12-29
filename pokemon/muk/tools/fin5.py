from fin import *
G=[(980,-250,0,5),(835,1400,0,5)]
if __name__=='__main__':
    X=(-400,-300,-200); Z=(2840,2880,2920,2960,3000); Y=[k*math.pi/6 for k in range(12)]
    K=[(x,z,y) for z in Z for x in X for y in Y]; J=[(G+[(x,z,y,0)],80,1.32,1.40,1) for x,z,y in K]
    with Pool(4) as p: O=p.map(h,J,chunksize=4)
    d={k:o[0] for k,o in zip(K,O)}; pickle.dump((X,Z,Y,d),open('g3tab.p','wb'))
    for z in Z:
        print(z)
        for x in X: print('   %d'%x,' '.join('%d'%d[(x,z,y)] for y in Y))
