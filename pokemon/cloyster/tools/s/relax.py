from S import *
import multiprocessing as mp
b=float(np.interp(4.2836,qq,RT[:,4]))
def f(a):
    d,s=a; C.setcon(b+d,119,56); return d,run((s,9,None))
with mp.Pool(4) as p: R=p.map(f,[(d,s) for d in(0,15,30,45,60,200) for s in range(3,9)],1)
for d in(0,15,30,45,60,200):
    r=max((x for x in R if x[0]==d),key=lambda x:x[1][0]); s,v=r[1]; print(d,round(s),sorted([round(x[1][0]) for x in R if x[0]==d]),[round(float(x),2) for x in v],sc(v)[1][:3,3],eye(v).round())
pickle.dump(R,open('s/relax.p','wb'))
