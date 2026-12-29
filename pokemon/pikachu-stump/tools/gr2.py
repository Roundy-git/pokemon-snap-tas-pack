from pl import *; sys.argv=["x","5"]; exec(open("evo2.py").read().split("def rnd")[0])
rng=np.random.default_rng(9); P=[];Q=[]
for _ in range(3000):
    x=[rng.uniform(3.837,3.855),0,2,rng.uniform(58.5,62.5),0,rng.uniform(.88,.915),5,rng.uniform(5,24),rng.uniform(.13,.17),rng.uniform(-.06,.08)]; P.append(mk(x)); Q.append(x)
R=prun(P,n=3); o=sorted(range(len(R)),key=lambda i:-R[i]['score'])
for i in o[:8]: print(R[i]['score'],R[i]['clr'][:2],R[i]['tot'][:2],R[i]['same'],[round(float(v),3) for v in Q[i]])
pickle.dump([(R[i]['score'],Q[i],P[i]) for i in o[:20]],open('best.p','wb'))
