# how well does the proxy track the true score: seqopt solutions at several stages
from sq import *
import multiprocessing as mp
C.prox2=None
def g(a):
    s0,q0,seed=a; u=np.zeros(12); b=np.zeros(24); s=C.seqopt(seed,1.,P_(s0),2,q0,.00008,.035,.06,60.,330.,P_(u),P_(b)); 
    t,v=cam([tuple(b[4+5*i:9+5*i]) for i in range(3)],b[0]-.02,b[0]+.02,0,.35,85.3,114.7,200,300); return round(s),round(t)
L=pickle.load(open('log_J1.p','rb')); f=min(L,key=lambda f:abs(f['T']-2320)); ap=[i for i in f['it'] if i['st']==2][-1]['p']; s0=np.array([x for r in fr(f) for x in r]+[ap[0],ap[2],338.])
with mp.Pool(4) as p: r=p.map(g,[(s0,1.22+.01*(i%8),i+1) for i in range(60)],1)
r=np.array([a for a in r if a[0]>1000]); print(sorted(map(tuple,r.tolist()),key=lambda a:-a[1])); print(np.corrcoef(r.T)[0,1],(r[:,0]-r[:,1]).mean(),(r[:,0]-r[:,1]).std())
