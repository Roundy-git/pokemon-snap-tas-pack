import sys; sys.path.insert(0,'/tmp/w/emu'); import os; os.environ['ARP_SKIP']='1'
from oracle import *; from emu import Emu; from gbi import *; import shutil,time
P0=sv[0x1e80:0x1e80+0x3a0]; W={0:0x800000,1:0x802000,2:0x804001,3:0x806000}
k,n=int(sys.argv[1]),int(sys.argv[2])
A=[(a,round(.5*i,2)) for a,m in((0,100),(1,103),(2,97),(3,65)) for i in range(m)]
while len(A)%3: A.append((3,32.))
S=[A[i:i+3] for i in range(0,len(A),3)][k::n]
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64','h%d'%k); shutil.copy('/tmp/w/emu/run_a/state/stub.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
def ph(s):
    p=P0
    for i,(a,t) in enumerate(s): p=p[:0x20+24*i]+struct.pack('>I',W[a])+p[0x24+24*i:]; p=setpk(p,i,200.,250.,-1140.,0.,t)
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
        r,a=st['got']; o,P=walk(r,a); g=groups(o); f=lambda t: np.array([[v[:3] for v in q[:3]] for q in t],'f4')
        G=g[1:]; s=S[st['i']]
        if st['i']==0 and k==0: OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P); print([(hex(q[0]),len(q[1])) for q in g])
        # groups alternate: pokemon z buffer, then back to the main one
        m=[q for q in G if len(q[1])]; 
        for j,x in enumerate(s): OUT[x]=[(hex(q[0]),f(q[1]),[z[3] for z in q[1]]) for q in (m[2*j:2*j+1] if len(m)>=6 else m[j:j+1])]
        st['i']+=1
        if st['i']>=len(S): e.stop()
        else: feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/pd%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
if k==0:
    for s,v in list(OUT.items())[1:5]: print(s,[(q[0],q[1].shape,q[1].reshape(-1,3).min(0).round(),q[1].reshape(-1,3).max(0).round()) for q in v])
