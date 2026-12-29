from fin import *
if __name__=='__main__':
    B=[(930,-220,0,5),(810,1360,0,5),(-160,2948,6.1,0)]; w=sys.argv[1]; K=[]
    if w=='2': K=[(x,z) for x in range(720,1201,60) for z in range(1160,1641,60) if r[1][int(round((z-4000-Z0)/10)),int(round((x-500-X0)/10))]]
    else: K=[(x,z) for x in range(640,1481,105) for z in range(-820,141,120) if r[0][int(round((z-4000-Z0)/10)),int(round((x-500-X0)/10))]]
    J=[([B[0],(x,z,0,5),B[2]] if w=='2' else [(x,z,0,5),B[1],B[2]],80,1.33,1.40,1) for x,z in K]; print(len(J),flush=True)
    with Pool(4) as p: O=p.map(h,J,chunksize=2)
    d={k:o[0] for k,o in zip(K,O)}; pickle.dump(d,open('f%s.p'%w,'wb')); X=sorted({k[0] for k in d}); print(X)
    for z in sorted({k[1] for k in d}): print('  ',z,[int(d.get((x,z),0)) for x in X])
