# fullN.py ROWFILE IDX TAG : whole run from power on (6710 run's start up to the egg, then the new inputs); checks the photo record, then Oak's menus
from photo import *
from rl import *
f,i,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3]; r=pickle.load(open(f,'rb'))[i]; a,_=pickle.load(open('fullF.p','rb')); t0=time.time()
e=Biz('full'+tag,secs=560)
for x in list(a[:4239])+[tuple(q) for q in r[6]]: e.step(*x)
for _ in range(6): e.step('Z')
rec=bytes(e.rd(0x800B0598,0x3a0)); print('photo identical',rec==r[7],sum(x!=y for x,y in zip(rec,r[7])),'%.0fs'%(time.time()-t0)); O=prun([rec],n=1)[0]; print('score',O['score'],O.get('same'),flush=True)
e.save('/srv/bz/w/FULL%s.State'%tag); pickle.dump((list(e.log),rec),open('full%s.p'%tag,'wb')); L=[]
def s(t): e.shot('/srv/bz/w/ok%s_%s.png'%(tag,t))
for k,x in enumerate(pickle.load(open('oakh.p','rb'))):
    e.step(*x); L.append(x)
    if k%300==299: s('%d'%k)
s('end'); print('oak done %.0fs'%(time.time()-t0)); e.close()
