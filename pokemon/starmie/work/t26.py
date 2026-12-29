import sys,pickle; sys.path[:0]=['/srv/bz/score']
from score import prun
X=[]
for f in sys.argv[1:]:
    b,par,O=pickle.load(open(f,'rb')); print(f,'want',b[0],b[6],b[1],len(O)); X+=[(f,o) for o in O]
R=prun([o[0] for f,o in X],n=4); Y=sorted(zip([r['score'] for r in R],range(len(X))),reverse=True)
for s,i in Y[:12]: f,o=X[i]; print(s,f,o[2:5],[round(z,3) for z in o[5]],{k:v for k,v in R[i].items() if k in('clr','tot','same','size','pose')})
f,o=X[Y[0][1]]; pickle.dump((Y[0][0],f,o),open('top.p','wb'))
