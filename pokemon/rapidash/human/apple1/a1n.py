# apple 1: stick y held for r steps, then let go; A at k1. When does the left one stop?
from hm import *
tag=sys.argv[1]; C=eval(sys.argv[2]); h=H('an'+tag,secs=112); T=time.time(); R=[]
h.load(); 
for (y,r,ks) in C:
    out=[]
    for k1 in ks:
        if time.time()-T>78: break
        h.e.load(W_+'S0.State'); e=h.e; h.A={}
        for k in range(k1): e.step('',0,y if k<r else 0)
        a=aimof(h); e.step('A',0,0); e.step('A',0,0); s=None
        for k in range(k1+2,76):
            e.step('R' if k>k1+3 else '',0,0)
            if k+1<57: continue
            h.k=k+1; q=h.ad(P2)
            if q and AN.get(e.w(e.w(q+0x58)+0x80)&0xffff,0)==5: s=k+1; break
        out.append((k1,round(a[1],3),s)); R.append((y,r,k1,a[1],s))
    print('stick',y,'for',r,':',' '.join('%d(%.2f)>%s'%o for o in out),flush=True)
h.e.close(); pickle.dump(R,open('a1n_%s.p'%tag,'wb'))
