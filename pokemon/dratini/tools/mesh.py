import sys; sys.path.insert(0,'/tmp/w/emu')
from oraclev import *; from emu import Emu; from gbi import *; import shutil,time,math
B=sv[0xdb00:0xdb00+0x3a0]
k,n=int(sys.argv[1]),int(sys.argv[2])
S=[(0,1.*i) for i in range(0,75)]+[(1,1.3*i) for i in range(0,60)]+[(2,.8*i) for i in range(0,90)]
S=S[k::n]; e=Emu('/tmp/w/snap.z64','me%d'%k); shutil.copy('/tmp/w/stubv.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
W=0x1fff
def ph(s):
    a,t=s; o=0x20; q=getpk(B,1); return B[:0x20]+struct.pack('>I5f',(147<<19)|(a<<13)|(38+a),t,*q[1:])+struct.pack('>I5f',8191<<19,*q)*11+B[0x20+24*12:]
def feed():
    e.wr(0x80510000,ph(S[st['i']])); e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,1); st['got']=None; st['f']=e.f
def cb(e):
    if e.f==5: e.load('stubv.st')
    if e.f==40: e.mem[:]=np.where((e.mem==0x800ae8f8),0,e.mem); feed(); return
    if e.f<=40: return
    if st['got'] is None:
        i=np.where(e.mem==0x800ae8f8)[0]
        if len(i): st['got']=(e.mem.copy(),4*int(i[0])-4-0x18)
    if e.w(0x80500008)==1 and st['got'] is not None:
        r,a=st['got']; o,P=walk(r,a); g=groups(o); r1=parse(e.rd(0x80680000,0x180)); f=lambda t: np.array([[v[:3] for v in q[:3]] for q in t],'f4')
        OUT[S[st['i']]]=([(f(x[1]),[q[3] for q in x[1]]) for x in g[1:3]],r1)
        if st['i']==0: OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P)
        e.mem[e.mem==0x800ae8f8]=0; st['i']+=1
        if st['i']>=len(S): e.stop(); return
        feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
    if time.time()-t0>70: e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/dm%d.p'%k,'wb'))
for s,v in list(OUT.items())[1:4]: print(s,[(x[0].shape,x[0].reshape(-1,3).min(0) if len(x[0]) else 0,x[0].reshape(-1,3).max(0) if len(x[0]) else 0) for x in v[0]],v[1]['clr'][:2],v[1]['score'])
print(len(OUT),time.time()-t0)
