from sl import *
t0=time.time(); ph=[];M=[]; X=float(sys.argv[1])
for i in range(36):
    for j in range(24):
        m=(43.45+.01*i,39.05+.01*j); ph.append(mk(at_x(X),None,25.0,*m)); M.append((i,j))
r=prun(ph); G={m:a['score'] for m,a in zip(M,r)}
print('px 43.45.. cols, py 39.05.. rows',time.time()-t0)
for j in range(24): print('%.2f '%(39.05+.01*j)+''.join({4080:'#',4060:'+'}.get(G[i,j],'.' if G[i,j]<4080 else '@') for i in range(36)))
