from ev import *; import time,sys,json
from idx import *
KN=[0,22,41,69,94,113,138,160,185,210,229,251,273,292,320,342,364,386,408,430,452,471,490,515,534,556,578,600,625,647,666,685]
OFF=int(sys.argv[6]) if len(sys.argv)>6 else 0
if OFF: KN=json.load(open('/srv/lp/kn%d.json'%OFF))
n0,n1=map(int,sys.argv[1:3]); hold=4096 if sys.argv[3]=='R' else 0; W=(202,395) if hold else (605,1090)
P={'F':[],'S':[[3.5085,10,3,256]],'B':[[3.5085,10,3,256],[3.5085,50,3,256]]}
J=[(n,d) for n in range(n0,n1) for d in sys.argv[4]]
def go(j):
    n,d=j; k=KN[n]
    L,ev=one(dict(tag='t%s%s%d_%d'%(sys.argv[3],d,n,OFF),hold=hold,seed=adv(1,k),i0=k,mp=P[d],blkend=6)); b,r=summ(L,ev)
    o=max(best(r,b[5][0],*W)); print(n,d,b[4],b[5],[round(q) for q in o],'<<<' if o[0]>3420 else '',flush=True)
    pickle.dump((b,r,o),open('/srv/lp/s5/%s%s%d%s.p'%(sys.argv[3],d,n,'_%d'%OFF if OFF else ''),'wb'))
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(int(sys.argv[5])) as x: list(x.map(go,J))
