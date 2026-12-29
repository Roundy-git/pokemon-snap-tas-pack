import sys; sys.path.insert(0,'/tmp/w/emu'); import os; os.environ['ARP_SKIP']='1'
from oracle import *; from emu import Emu; from gbi import *; import shutil,time
P0=sv[0xc8e0:0xc8e0+0x3a0]
k,n=int(sys.argv[1]),int(sys.argv[2])
POSE={5:83,12:81,20:82}
A=[(5,float(t)) for t in range(0,122)]+[(7,float(t)) for t in range(0,61,3)]+[(a,float(t)) for a in(0,1,2,8,9,16,17) for t in range(0,60,6)]+[(a,float(t)) for a in(12,20) for t in range(0,122,6)]
S=A[k::n]
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64','h%d'%k); shutil.copy('/tmp/w/emu/run_a/state/stub.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
def ph(s):
    a,t=s; p=P0; w=struct.pack('>I',(137<<19)|(a<<13)|POSE.get(a,0)); p=p[:0x20]+w+p[0x24:]; p=setpk(p,0,282.,10.,-90.,0.,t); return p[:0x38]+b'\xff'*4+p[0x3c:]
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
        if st['i']==0:
            if k==0: OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P); print([(hex(q[0]),len(q[1])) for q in g],parse(e.rd(0x80680000,0x180))['score'])
        m=[q for q in g[1:] if len(q[1])]; OUT[s]=f(m[0][1])-np.array([282.,10.,-90.],'f4') if m else None
        st['i']+=1
        if st['i']>=len(S): e.stop()
        else: feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/pg%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
if k==0: print([(s,v.shape,v.reshape(-1,3).min(0).round(),v.reshape(-1,3).max(0).round()) for s,v in OUT.items() if s!='terrain'][:4])
