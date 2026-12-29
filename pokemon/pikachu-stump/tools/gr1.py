from pl import *; sys.argv=["x","5"]; exec(open("evo2.py").read().split("def rnd")[0])
P=[];Q=[]
for u in np.arange(.84,.96,.01):
  for t2 in (2,8,14,20,26,40,60,90,110):
    for m in (3.835,3.845,3.855):
      for ox in (.05,.075,.1,.125,.15,.17):
        for oy in (-.03,.05): x=[m,0,2,60.5,0,u,5,t2,ox,oy]; P.append(mk(x)); Q.append(x)
print(len(P)); R=prun(P,n=4); o=sorted(range(len(R)),key=lambda i:-R[i]['score'])
for i in o[:12]: print(R[i]['score'],R[i]['clr'][:2],R[i]['tot'][:2],R[i]['same'],[round(float(v),3) for v in Q[i]])
