from ks4 import *
B=[(603, 1), (622, 1), (644, 1), (663, 1), (682, -1), (701, -1), (724, -1), (753, -1), (775, 1), (797, 1), (829, 1), (1044, -1)]
print('base',st(B)); Z,_=sim(B); print([(n,round(Z[n],1)) for n in range(820,856,3)])
c0,a0,z0,_=st(B); R=[]
for i in range(-1,7):
  for j in range(-4,8):
    for k in range(-8,10):
      for l in range(-2,6):
        P=[list(p) for p in B]; P[8][0]+=i; P[9][0]+=j; P[10][0]+=k; P[11][0]+=l; P=[tuple(p) for p in P]
        if any(P[m+1][0]-P[m][0]<20 for m in range(7,11)): continue
        c,a,z,_=st(P); 
        if c==c0 and a-a0 in(2,3) and abs(z-z0+.5)<.8: R.append((abs(i)+abs(j)+abs(k)+abs(l),a-a0,round(z-z0,1),P[8:]))
R.sort(key=lambda r:r[0]); print(*R[:10],sep='\n')
