import r1; from fin import *
tag=sys.argv[1]; a=[float(v) for v in sys.argv[2:4]]
x=pickle.load(open('am_a.p','rb'))[0]
e=R('full'+tag,secs=900); e.watch=False; e.sp={}
menu(e,4)
while e.n<510: e.step()
for q in pickle.load(open('b78d6.log','rb')): e.step(*q)
print('b78d6',sig(e),e.n,flush=True); e.tg='full'+tag; ride(e,K=7); n1=e.n
r,last=run(e,'full',0.,x[1],x[2],x[3],4036,a[0],a[1],cont=True)
E_=struct.unpack('>6f',r[8:32]); print('aim',ang(E_),ages(r),'n',e.n,len(e.log)); e.save('/srv/bz/w/SHOT%s.State'%tag); e.shot('/srv/bz/w/SHOT%s.png'%tag); pickle.dump((e.log,r),open('full_%s.p'%tag,'wb')); e.close()
from oracle import prun
o=prun([r],n=1)[0]; print('SCORE',o['score'],o['same'],o['clr'][:3])
