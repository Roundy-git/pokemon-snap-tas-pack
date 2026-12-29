# a1r.py tag seed centres : apple 1 with human errors (stick height sd 4, let go and A sd .7 frame each)
from hm import *
tag,sd=sys.argv[1],int(sys.argv[2]); CS=eval(sys.argv[3]); h=H('ar'+tag,secs=114); T=time.time(); rng=np.random.RandomState(sd); C={}; O=[]
def go(y,r,k1):
    if (y,r,k1) in C: return C[(y,r,k1)]
    h.e.load(W_+'S0.State'); e=h.e; h.A={}
    for k in range(k1): e.step('',0,y if k<r else 0)
    e.step('A',0,0); e.step('A',0,0); s=0
    for k in range(k1+2,66):
        e.step('R' if k>k1+3 else '',0,0)
        if k+1<58: continue
        h.k=k+1; q=h.ad(P2)
        if q and AN.get(e.w(e.w(q+0x58)+0x80)&0xffff,0)==5: s=k+1; break
    C[(y,r,k1)]=s; return s
h.load()
while time.time()-T<82:
    a,b,c=rng.randn(3)
    for (y,r,k1) in CS: k=max(5,int(round(k1+.7*c))); O.append(((y,r,k1),go(min(80,2*int(round((y+4*a)/2))),max(3,min(k,int(round(r+.7*b)))),k)))
h.e.close(); pickle.dump((O,C),open('a1r_%s.p'%tag,'wb'))
