# bmap.py tag base.k n0 k yaws pits tend : from a recorded run's inputs up to step n0, throw at k with each aim; stops of middle, right, left
from hm import *
tag,base,n0,k3,YW,PT_,TE=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),eval(sys.argv[5]),eval(sys.argv[6]),int(sys.argv[7]); r=int(sys.argv[8]) if len(sys.argv)>8 else 0; who=sys.argv[9] if len(sys.argv)>9 else 'R'
I=pickle.load(open(base,'rb')); h=H('bm'+tag,secs=110); h.load(); T=time.time(); R=[]
for b,x,y in I[:n0]: h.step(b,x,y)
h.e.save(W_+'BM'+tag+'.State')
def st():
    e=h.e; o={}
    for x,n in ((P1,'M'),(P3,'R'),(P2,'L')):
        a=h.ad(x)
        if a: o[n]=AN.get(e.w(e.w(a+0x58)+0x80)&0xffff,0)
    return o
for yw in YW:
    h.load('BM'+tag,n0); sv=None
    if k3-n0>24:
        while h.k<k3-16: h.to(yw,PT_[0],'',mx=78,sl=25,gain=500)
        h.e.save(W_+'BN'+tag+'.State'); sv=(h.sx,h.sy)
    for pt in PT_:
        if time.time()-T>74: break
        if sv: h.load('BN'+tag,k3-16); h.sx,h.sy=sv
        else: h.load('BM'+tag,n0)
        while h.k<k3: h.to(yw,pt,'',mx=78,sl=25,gain=500)
        a=aimof(h); h.e.step('A',0,0); h.e.step('A',0,0); h.k+=2; o={}
        while h.k<TE:
            h.e.step('R' if h.k<k3+2+r else '',0,0); h.k+=1
            if h.k<k3+8: continue
            for n,v in st().items():
                if v==5 and n not in o and not(n=='L' and h.k<295): o[n]=h.k
            if who in o: break
        R.append((k3,round(a[0],3),round(a[1],3),o.get('M'),o.get('R'),o.get('L'))); print(*R[-1],flush=True)
h.e.close(); pickle.dump(R,open('bm_%s.p'%tag,'wb'))
