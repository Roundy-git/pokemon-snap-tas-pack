from fin import *
G=[(986,-356,2.54,5),(916,1391,3.51,5)]
if __name__=='__main__':
    ys=[0,1.57,3.14,4.71]; K=[(x,z,y,a) for z in(2860,2900,2940,2980,3020) for x in(-420,-360,-300,-240) for y in ys for a in (80,)]
    J=[(G+[(x,z,y,0)],a,1.3,1.42,1) for x,z,y,a in K]
    with Pool(4) as p: O=p.map(h,J,chunksize=1)
    d={k:o[0] for k,o in zip(K,O)}
    for z in(2860,2900,2940,2980,3020): print(z,'  '.join('%d:'%x+','.join('%d'%d[(x,z,y,80)] for y in ys) for x in(-420,-360,-300,-240)))
    pickle.dump(list(zip(K,O)),open('fin3.p','wb'))
