from jp import *
R=pickle.load(open('st/track3.p','rb')); ks=sorted(R); who=8056
def pos(T):
    a=max(k for k in ks if k<=T); return [m for m in R[a][0] if m[1]==who][0][4]
targ=lambda t:(lambda p:(p[0],p[1]+50,p[2],58.))(pos(t+1))
g=JG('k8',50); g.load('o4540'); h=ridethrow(g,'A',targ,4676,4686,4681,seed=5,secs=9,turn=(0,),fl=(15,80)); print(h,g.T())
for i in range(60):
    g.step('')
    if i%4==0:
        it=g.items(); print(g.T(),[(x['id'],x['st'],[round(v) for v in x['p']]) for x in it],[round(v) for v in pos(g.T())])
g.e.close()
