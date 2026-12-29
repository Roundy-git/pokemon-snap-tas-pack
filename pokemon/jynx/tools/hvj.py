import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *; from emu import Emu; from gbi import *; import shutil,time
P0=sv[0xabe0:0xabe0+0x3a0]; J=[(159.238,-1699.49,1396.93,9.487175),(-85.031,-1699.47,853.413,6.813164)]
k,n=int(sys.argv[1]),int(sys.argv[2])
S=([(5,float(i)) for i in range(120)]+[(0,0.),(3,0.),(3,45.),(4,0.),(4,60.)])[k::n]
e=Emu('/tmp/w/snap.z64','h%d'%k); shutil.copy('/tmp/w/stub.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
def ph(s):
    a,t=s; p=P0
    for i in range(2): p=p[:0x20+24*i]+struct.pack('>I5f',(124<<19)|(a<<13)|17,t,*J[i])+p[0x38+24*i:]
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
        if st['i']==0: OUT['terrain%d'%k]=(f(g[0][1]),[q[3] for q in g[0][1]],P)
        st['i']+=1
        if st['i']>=len(S): e.stop()
        else: feed()
    elif e.f>st['f']+(400 if st['i']==0 else 60): print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
    if time.time()-t0>90: e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/jm%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
for s,v in list(OUT.items())[:3]:
    if s!='terrain0' and not isinstance(s,str): print(s,[(q[0],q[1].shape,q[1].reshape(-1,3).min(0).round(),q[1].reshape(-1,3).max(0).round(),set(q[2])) for q in v[0] if len(q[1])],v[1])
    else: print(v[0].shape,v[0].reshape(-1,3).min(0),v[0].reshape(-1,3).max(0),set(v[1]))
