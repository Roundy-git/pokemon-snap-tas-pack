import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *; from emu import Emu; from gbi import *; import shutil,time
P0=sv[0x1ae0:0x1ae0+0x3a0]
k,n=int(sys.argv[1]),int(sys.argv[2])
S=([(a,round(.5*i,2)) for a in(0,1) for i in range(80)])[k::n]
e=Emu('/tmp/w/snap.z64','h%d'%k); shutil.copy('/tmp/w/stub.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
def ph(s):
    a,t=s; p=P0
    for i in range(4): p=p[:0x20+24*i]+struct.pack('>If',(14<<19)|(a<<13),t)+p[0x28+24*i:]
    return p
def feed():
    e.mem[e.mem==0x800ae8f8]=0
    e.wr(0x80510000,ph(S[st['i']])); e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,1); st['got']=None; st['f']=e.f
def cb(e):
    if e.f==5: e.load('stub.st')
    if e.f==12: feed(); return
    if e.f<=12: return
    if st['got'] is None:
        i=np.where(e.mem==0x800ae8f8)[0]
        if len(i): st['got']=(e.mem.copy(),4*int(i[0])-4-0x18)
    if e.w(0x80500008)==1 and st['got'] is not None:
        r,a=st['got']; o,P=walk(r,a); g=groups(o); r1=parse(e.rd(0x80680000,0x180)); f=lambda t: np.array([[v[:3] for v in q[:3]] for q in t],'f4')
        s=S[st['i']]; OUT[s]=([(hex(q[0]),f(q[1]),[z[3] for z in q[1]]) for q in g[1:]],r1)
        if s==(0,0.): OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P)
        st['i']+=1
        if st['i']>=len(S): e.stop()
        else: feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/kk%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
if k==0:
    for s,v in list(OUT.items())[:3]:
        if s!='terrain': print(s,[(q[0],q[1].shape,q[1].reshape(-1,3).min(0).round(),q[1].reshape(-1,3).max(0).round()) for q in v[0]],v[1])
        else: print(v[0].shape)
