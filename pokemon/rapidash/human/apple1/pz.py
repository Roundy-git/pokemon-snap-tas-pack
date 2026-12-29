# pausing: does the world freeze, and does an A press during the un-pause become a throw on the first frame?
from hm import *; from shf import plan
h=H('pz',secs=112); e=h.e; h.load(); P=plan()
for b,x,y in P[:200]: h.step(b,x,y)
e.save(W_+'PZ.State'); T=time.time()
def clock():
    h.k=8; q=h.ad(P1); u=e.w(e.w(q+0x48)+0x4c) if q else 0; return round(e.rf(u+8)+h.O[0]) if u else None
def go(nm,inp,n=110,shots=()):
    e.load(W_+'PZ.State'); L=[];I0=len(items(e)); out=[]; pv=None
    for i in range(n):
        b,x,y=inp(i); e.step(b,x,y); c=clock(); I=len(items(e)); a=aimof(h); w=(c,I)
        if i in shots: e.shot(W_+'pz_%s_%d.png'%(nm,i)); os.system('chmod a+r '+W_+'pz_*.png')
        out.append((i,c,I,round(a[0],3)))
    mv=[(o[0],o[1]) for j,o in enumerate(out) if j and o[1]!=out[j-1][1]]
    print(nm,'items',I0,[(o[0],o[2]) for j,o in enumerate(out) if j==0 or o[2]!=out[j-1][2]],'\n  world moved at frames',[m[0] for m in mv],'\n  aim change frames',[o[0] for j,o in enumerate(out) if j and o[3]!=out[j-1][3]][:40],flush=True)
N=('',0,0)
go('none',lambda i:N,20)
go('pause',lambda i:('Start',0,0) if i in(4,5) or i in(50,51) else N,75,(5,10,20,40,52,54,56,60))
go('Abuf',lambda i:('Start',0,0) if i in(4,5) else ('Start A',0,0) if i in(50,51) else N,75)
go('Aheld',lambda i:('Start',0,0) if i in(4,5) else ('Start A',0,0) if i in(50,51) else ('A',0,0) if i>45 else N,75)
print('%.0f'%(time.time()-T)); e.close()
