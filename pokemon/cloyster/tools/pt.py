from fs import *
import time,random,io,contextlib
w=int(sys.argv[1]); C=eval(sys.argv[2]); N=sys.argv[3]; TG=sys.argv[4]; sd=float(sys.argv[5]); g=G('w%d'%w,116); t0=time.time(); R=random.Random(w*7+hash(TG)%1000); L=[]; c=0
def flush():
    global L
    O=oracle.prun([x[1]['b'] for x in L],n=1)
    for (cfg,r),o in zip(L,O):
        print(cfg[0],cfg[4],'k3',r['k3'],'view %.4f %.4f'%rec_view(r['b'])[1:],o['score'],o['same'],o['clr'][:3],flush=True)
        if o['score']>=5310: pickle.dump((cfg,r,o,N),open('shots/%s_%d_%d_%d.p'%(TG,o['score'],w,len(cfg)+int(r['T'])+R.randrange(9999)),'wb'))
    L=[]
_run=oracle.prun
def sh(cfg):
    n,ty,tp,zi,P,y,p,ST=cfg; r=shoot(g,N,n,ty,tp,zi,P,y,p,ST); r['b']=order(r); return r
def order(r):
    b=r['b']; m=min(range(3),key=lambda i:(lambda d:min(d,59-d))(abs(oracle.getpk(b,i)[0]-(.8*(r['k3']-1+K23)%59)))); L_=[b[0x20+24*i:0x38+24*i] for i in range(3)]; return b[:0x20]+L_[m]+b''.join(L_[i] for i in range(3) if i!=m)+b[0x68:]
while time.time()-t0<96:
    n,ty,tp,zi,P,y,p,ST=R.choice(C); cfg=(n,ty,tp,zi,P,y+R.gauss(0,sd),p+R.gauss(0,sd),ST); L.append((cfg,sh(cfg)))
    if len(L)>=8: flush()
if L: flush()
g.e.close()
