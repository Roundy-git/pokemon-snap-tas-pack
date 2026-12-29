from ra import *
import random
D=pickle.load(open('vt.p','rb')); K=list(D); R=prun([D[k][2] for k in K]); print([(k[1],round(D[k][0][0],3),r['score']) for k,r in zip(K,R)])
p=pickle.load(open('best.ph','rb')); y,t=ya(p)
G=grid(p,[y+.01*i for i in range(-6,7)],[t+.01*i for i in range(-4,5)])
print(sorted((round(g[1]-y,3),round(g[2]-t,3),g[0]) for g in G if g[0]>=5810)); print(len(G), y,t)
