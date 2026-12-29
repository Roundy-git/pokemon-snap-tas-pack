from jp import *
pw=int(sys.argv[1]); I0=pickle.load(open('st/k3.p','rb'))[0]; I=pickle.load(open('st/h6a.p','rb'))[0]; J3=0xb438; t0=time.time()
g=JG('tb%d'%pw,75); g.load('k3'); 
for u in I[len(I0):4366]: g.step(*u)
g.save('mid%d'%pw); 
V=[(n,32+a,40+sy,ty) for n in range(2,6) for a in (0,1,-1,2) for sy in (0,3,-3) for ty in (70,60,80)]; V=[v for i,v in enumerate(V) if i%3==pw]
g0=np.random.default_rng(1); V=[V[i] for i in g0.permutation(len(V))]; ok=0
for n,a,sy,ty in V:
    if time.time()-t0>68: break
    g.load('mid%d'%pw)
    for u in [('',0,0)]*n+[('',80,sy)]*a+[('',0,0),('',0,ty)]+[('',0,0)]*3+[('A',0,0)]*2: g.step(*u)
    w=watch(g,J3,'8bf00',90); print((n,a,sy,ty),w,flush=True)
    if w==3079: g.save('h6n%d'%pw); print('exact',g.z.m); break
g.e.close()
