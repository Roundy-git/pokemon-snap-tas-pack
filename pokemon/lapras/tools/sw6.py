from ev import *; import json,sys,time
from idx import *
os.makedirs('/srv/lp/s6',exist_ok=True)
P={'F':[],'S':[[3.5085,10,3,256]],'B':[[3.5085,10,3,256],[3.5085,50,3,256]]}
nd=json.load(open(sys.argv[1])); J=[(l,k,s,m) for l,k,s in nd for m in sys.argv[2].split(',')]
def go(j):
    l,k,s,m=j; fn='/srv/lp/s6/%s_%d.p'%(m,k)
    if os.path.exists(fn): return
    hold=4096 if m[0]=='R' else 0; a=dict(tag='u%s%d'%(m,k),hold=hold,mp=P[m[1]],blkend=6)
    if k: a.update(seed=adv(1,k),i0=k)
    L,ev=one(a); b,r=summ(L,ev); os.remove('/tmp/w/rt/%s.p'%a['tag'])
    pickle.dump((b,r),open(fn,'wb'))
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as x: list(x.map(go,J))
print('done')
