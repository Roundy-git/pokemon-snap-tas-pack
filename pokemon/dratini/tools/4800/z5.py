from z2 import *
K,PH,F,LG,R=pickle.load(open('z1_1.p','rb')); X=F[3]; y0,p0=look(X)[1:]
A=range(25,37); B=list(range(74,86,1))+list(range(126,142)); G=[(a,b) for a in A for b in B]
r=dict(zip(G,prun([fx(X,y0-a*.0003125,p0+b*.0001875) for a,b in G],n=4))); print('b',B)
for a in A: print(a,[r[a,b]['score']-4000 for b in B])
