from aimg import *; import time
rnd=random.Random(7); ks=[38,40,42,44,46,50,52,54,56,58]; T0=time.time(); A=[]
while time.time()-T0<float(sys.argv[4]):
    Q=[(rnd.choice(ks),rnd.uniform(-.10,.045),rnd.uniform(-.09,.07)) for _ in range(1000)]; M=[]
    for k,y,p in Q: y0,p0=base(O[k][3]); M.append(mod(O[k][3],y0+y,p0+p))
    A+=[(r['score'],q) for q,r in zip(Q,prun(M,n=4))]
    pickle.dump(A,open('dense.p','wb'))
