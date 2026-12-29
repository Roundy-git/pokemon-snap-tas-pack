# odds under human-sized error. each centre gets many jittered shots, real scoring. args seed secs centres.p out
import dg; from dg import *; import time,shutil
from emu import Emu
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd); C=pickle.load(open(sys.argv[3],'rb'))[(sd-1)%4::4]
R=[]; st={}; t0=time.time(); e=Emu('/tmp/w/snap.z64','hu%d'%sd); shutil.copy('/tmp/w/stub.st',e.R+'state/')
SM,SC,SY,SP=[float(x) for x in sys.argv[5].split(',')]; i0=[0]
def gen():
    o=[]
    for _ in range(100):
        i=i0[0]%len(C); i0[0]+=1; c=C[i]; g=random.gauss
        kind,m0,sep0,yo,po=c; U=lambda m:random.randint(-m,m); H=int(SM); sep=sep0+U(H); ap=random.choice([-1,0,0,1]) if SC else 0
        if kind=='n': mt=m0+.0002*U(int(H*1.5))-.00032*U(H)+.00002*U(H)-.0002*(sep-18)+.00101*ap+g(0,.0002 if H else 0)
        else: mt=m0-.000348*U(H)-.0002*(sep-18)+.00101*ap+(.002*U(H) if kind=='t' else 0)
        cp=max(0,.01*sep-.075); E=eye(mt,cp)
        o.append((i,(mt,cp,math.atan2(1137-E[0],1462.78-E[2])-.0072+yo+g(0,SY),-.007+po+g(0,SP),0,5.85+1.3*ap)))
    return o
def feed():
    st['c']=gen()
    for i,(_,c) in enumerate(st['c']): e.wr(0x80510000+i*0x3a0,photo(*c))
    e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,100)
def cb(e):
    if e.f==5: e.load('stub.st')
    if e.f==12: feed()
    if e.f>12 and e.w(0x80500008)==100:
        for i,(ci,c) in enumerate(st['c']):
            r=parse(e.rd(0x80680000+i*0x180,0x180)); R.append((C[ci],r['score'],r['same'],c))
        if time.time()-t0>TL: e.stop()
        else: feed()
e.run(cb); pickle.dump(R,open(sys.argv[4]+'%d.p'%sd,'wb'))
