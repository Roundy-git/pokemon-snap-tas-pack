from photo import *
from rl import *
# trim.py SWEEP IDX THR : zero every stick value with |v|<=THR (kick..photo), replay from block 4, compare
f,i,thr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); r=pickle.load(open(f,'rb'))[i]; k=pickle.load(open('kick.p','rb')); inp=k+r[6]
z=lambda v:0 if abs(v)<=thr else v
new=[(b,z(x),z(y)) if 'Z' not in b else (b,x,y) for b,x,y in inp]
e=Biz('trim%d'%thr,secs=200); e.step(); e.load('/srv/bz/w/b4.State'); t0=time.time(); print('changed',sum(a!=b for a,b in zip(inp,new)),flush=True)
for n,x in enumerate(new):
    e.step(*x)
    if n%500==0 or n==len(k)-1: print(n,e.w(0x80040CF4),cart(e)['p'],np.round(aim(e)[1:],5),'%.0fs'%(time.time()-t0),flush=True)
for _ in range(6): e.step('Z')
rec=bytes(e.rd(0x800B0598,0x3a0)); print('thr',thr,'photo identical',rec==r[7],prun([rec],n=1)[0]['score']); pickle.dump((new,rec),open('trim%d.p'%thr,'wb')); e.close()
