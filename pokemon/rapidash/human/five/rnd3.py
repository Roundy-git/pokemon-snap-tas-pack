# apple 3 alone: random time/aim errors around a given aim; where do middle and right stop
from hm import *; from shf import plan
tag=sys.argv[1]; k0,y0,q0=eval(sys.argv[2]); sa=float(sys.argv[3]); st=float(sys.argv[4]); rng=np.random.RandomState(int(sys.argv[5])); h=H('rd'+tag,secs=110); h.load(); P=plan(); T=time.time(); R=[]
for b,x,y in P[:200]: h.step(b,x,y)
h.e.save(W_+'RD'+tag+'.State')
def st_():
    e=h.e; o={}
    for x,n in ((P1,'M'),(P3,'R')):
        a=h.ad(x)
        if a: o[n]=AN.get(e.w(e.w(a+0x58)+0x80)&0xffff,0)
    return o
while time.time()-T<72:
    k=k0+int(round(st*rng.randn())); y,q=y0+sa*rng.randn(),q0+sa*rng.randn(); h.load('RD'+tag,200)
    while h.k<k: h.to(y,q,'',mx=78,sl=40,gain=1100)
    a=aimof(h); h.e.step('A',0,0); h.e.step('A',0,0); h.k+=2; M=Rr=None
    while h.k<304:
        h.e.step('R' if h.k<k+4 else '',0,0); h.k+=1
        if h.k<k+8: continue
        s=st_()
        if M is None and s.get('M')==5: M=h.k
        if Rr is None and s.get('R')==5: Rr=h.k; break
    R.append((k,round(a[0],3),round(a[1],3),M,Rr)); print(*R[-1],flush=True)
h.e.close(); pickle.dump((sys.argv,R),open('rd_%s.p'%tag,'wb'))
