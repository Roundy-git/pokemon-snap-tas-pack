import sys; sys.path[:0]=['/tmp/w/emu','/srv/bb/s']
from oracle import *; from emu import Emu; from gbi import *; import shutil,time,numpy as np
P0=open('/srv/bb/p5690.bin','rb').read()[:0x3a0]
k,n=int(sys.argv[1]),int(sys.argv[2])
W0={a:1<<19|a<<13|{6:96,7:97,8:98,9:99}.get(a,0) for a in range(10)}
AN={0:120,1:320,2:50,3:80,4:80,5:80,6:70,7:20,8:142,9:176}; S=[(a,float(t)) for a in AN for t in range(0,AN[a],2 if a==1 else 1)]; S=[S[i:i+8] for i in range(0,len(S),8)][k::n]
pos=lambda j:(j*1000.-3500,1500.,3000.,0.)
def ph(s):
    p=setf(P0,8,0.,1500.,-1000.,0.,1500.,-980.)
    for i in range(12): p=p[:0x20+24*i]+(struct.pack('>I5f',W0[s[i][0]],s[i][1],*pos(i)) if i<len(s) else struct.pack('>I5f',0xfff80000,0,0,0,0,0))+p[0x38+24*i:]
    return p
e=Emu('/tmp/w/snap.z64','h%d'%k); shutil.copy('/tmp/w/emu/run_a/state/stub.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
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
        r,a=st['got']; o,P=walk(r,a); g=groups(o); f=lambda t: np.array([[v[:3] for v in q[:3]] for q in t],'f4')
        s=S[st['i']]
        if st['i']==0: print([(hex(q[0]),len(q[1])) for q in g],parse(e.rd(0x80680000,0x180)),flush=True); OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P)
        m=[q for q in g[1:] if hex(q[0]).endswith('a000000') and len(q[1])]
        if len(m)!=len(s): print('bad',s,len(m))
        for j,q in enumerate(m[:len(s)]): OUT[s[j]]=(f(q[1])-np.array(pos(j)[:3],'f4'),[z[3] for z in q[1]])
        st['i']+=1
        if st['i']>=len(S): e.stop()
        else: feed()
    elif e.f>st['f']+(400 if st['i']==0 else 60): print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
    if time.time()-t0>100: print('T'); e.stop()
e.run(cb); pickle.dump(OUT,open('/srv/bb/s/mk%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
