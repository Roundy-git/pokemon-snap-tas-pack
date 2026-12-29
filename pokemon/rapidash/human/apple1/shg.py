# shf.py tag "[dict(d1=..,d2=..,d3=..,d4=..,r=..,rl=..),..]" [kA list] [aims]: TAS inputs with one throw shifted, then real photos at several aims
from ph import *; from lab import lab
def plan(st=60,fr=7,d1=0,d2=0,d3=0,d4=0,r=2,rl=0):
    I=[x for x in pickle.load(open('/tmp/r/Lt0.k','rb')) if isinstance(x,list)][0]; N=('',0,0)
    a=[('',0,st)]*min(fr,7+d1)+[N]*max(0,7+d1-fr)+[('A',0,0)]*2; a+=I[9:12]; a+=[('R',0,0)]*(52-len(a)); a+=I[52:100]
    if rl: a=a[:12]+a[12:]  # rl changes R release near 136 below
    b=list(I[100:137]); 
    if rl<0: b=[(x[0] if j<len(b)-1+rl else '',x[1],x[2]) for j,x in enumerate(b)]
    if d2<0: b=b[:32+d2]+b[32:]
    b+=[N]*max(d2,0)+[('A',0,0)]*2; c=list(I[139:230]); m=30  # steady left segment
    c=c[:m]+[c[m]]*max(-d2,0)+c[m+max(d2,0):]
    if d3<0: c=c[:50]+c[50-d3:]
    c+=[N]*max(d3,0)+[('A',0,0)]*2
    e=[('R',0,0)]*r+[N]*(12-r+max(-d3,0)-max(d3,0))+list(I[244:278]); P=a+b+c+e
    P+=[('',18,0)]*0
    if d4<0: P=P[:d4]
    P+=[N]*max(d4,0)+[('A',0,0)]*2; return P
if __name__=='__main__':
    tag=sys.argv[1]; V=eval(sys.argv[2]); KA=eval(sys.argv[3]) if len(sys.argv)>3 else [316]; Y=eval(sys.argv[4]) if len(sys.argv)>4 else [.41,.43,.45,.475]; PI=eval(sys.argv[5]) if len(sys.argv)>5 else [-.01]
    d=D('sh'+tag,'S0',secs=112); T=time.time(); W=[]
    for v in V:
        if time.time()-T>62: print('no time for',v); break
        d.load('S0'); d.sx=d.sy=0; d.ev=[]; P=plan(**v)
        for b,x,y in P: d.step(b,x,y)
        d.sx=d.sy=0; d.save('SH'+tag); ks=d.k; ev0=list(d.ev); R=[]; ev=None
        for kA in KA:
            for y in Y:
              for p in PI:
                d.load('SH'+tag); d.sx=d.sy=0
                while d.k<298: d.steer(y,p,'',mx=75,sl=12,gain=420)
                while d.k<kA: d.step('Z',0,0)
                if ev is None: ev=[e for e in ev0]+[e for e in d.ev if e not in ev0]; s=snap(d)
                d.step('Z A',0,0); d.step('Z A',0,0)
                for i in range(6): d.step('Z',0,0)
                R.append((kA,y,bytes(d.e.rd(0x800B0598,0x3a0))))
        W.append((v,ks,ev,s,R))
    d.e.close()
    for v,ks,ev,s,R in W:
        O=prun([r[2] for r in R],n=1); st={}
        for e in ev:
            if e[2]=='3810' and (e[0]<100 or e[0]>235): st.setdefault({0x6030:'p1',0x8d30:'p2',0xba30:'p3'}.get(e[1]&0xfffff,hex(e[1])),[]).append(e[0])
        print('==',v,'throw4 done',ks,st,'p %.4f lat %.3f'%(s['p'],d.c['lat']),'BEST',max(o['score'] for o in O))
        for (kA,y,b),o in zip(R,O): ya,pi,N=lab(b); print('  ',kA,'%.3f'%ya,o['score'],o['same'],(o['score']-o['same'])//2,''.join(N),o['clr'][:3],o['pic'][:3])
    pickle.dump(W,open('shf_%s.p'%tag,'wb'))
