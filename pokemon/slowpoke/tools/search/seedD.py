import pickle,glob,numpy as np
rng=np.random.default_rng(3); P=[p for f in glob.glob('/tmp/w/s1[12]_*.p') for p in pickle.load(open(f,'rb'))]; P.sort(key=lambda p:-p[1]); O=[]
B=[p for p in P if p[5][0]-p[3][0]<=10][:40]; near=[(5900,-4425),(5825,-4500),(5880,-4470),(5975,-5100),(6050,-5025),(6000,-5080),(5950,-4450)]
for p in B:
    for s in near:
        q=p[2].copy(); q[5]=s[0]+rng.normal()*25; q[6]=s[1]+rng.normal()*25; q[11]=14.9; q[7]=rng.uniform(0,6.28); O.append((0,rng.random(),q,0,0,0))
pickle.dump(O,open('/tmp/w/gD.p','wb')); print(len(O))
