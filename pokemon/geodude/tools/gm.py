import sys; sys.path.insert(0,'/tmp/w/emu')
from oraclev import *; import math,numpy as np,shutil,time
from emu import Emu; from gbi import *
k,n=int(sys.argv[1]),int(sys.argv[2])
S=[(0,round(.35*i,2)) for i in range(86)]+[(5,round(.35*i,2)) for i in range(86)]+[(1,.5*i) for i in range(43)]+[(3,.5*i) for i in range(39)]+[(4,.5*i) for i in range(59)]
S=S[k::n]; e=Emu('/tmp/w/snap.z64','gm%d'%k); shutil.copy('/tmp/w/stubv.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
P0=sv[0x5fc0:0x5fc0+0x3a0]
def feed():
    a,t=S[st['i']]; p=P0; o=0x20+24
    p=p[:o]+struct.pack('>I5f',(74<<19)|(a<<13),t,*getpk(P0,1)[1:])+p[o+24:]
    p=p[:0x20]+struct.pack('>I5f',(74<<19),0.,4889,9000,-1128,5.)+p[0x38:]
    e.wr(0x80510000,p); e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,1); st['got']=None; st['f']=e.f
def cb(e):
    if e.f==5: e.load('stubv.st')
    if e.f==40: e.mem[:]=np.where((e.mem==0x800ae8f8),0,e.mem); feed(); return
    if e.f<=40: return
    if st['got'] is None:
        i=np.where(e.mem==0x800ae8f8)[0]
        if len(i): st['got']=(e.mem.copy(),4*int(i[0])-4-0x18)
    if e.w(0x80500008)==1 and st['got'] is not None:
        r,a=st['got']; o,P=walk(r,a); g=groups(o); r1=parse(e.rd(0x80680000,0x180))
        f=lambda t: np.array([[v[:3] for v in q[:3]] for q in t],'f4')
        OUT[S[st['i']]]=([(f(x[1]),[q[3] for q in x[1]]) for x in g[1:]],r1)
        if st['i']==0: OUT['terrain%d'%k]=(f(g[0][1]),[q[3] for q in g[0][1]]); print([len(x[1]) for x in g],r1)
        e.mem[e.mem==0x800ae8f8]=0; st['i']+=1
        if st['i']>=len(S): e.stop(); return
        feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/gm%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
