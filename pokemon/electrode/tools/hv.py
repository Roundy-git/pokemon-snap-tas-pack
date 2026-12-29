from el import *; from emu import Emu; from gbi import *; import shutil,time
k,n=int(sys.argv[1]),int(sys.argv[2])
S=[('e',round(.8*i,1)) for i in range(338)]+[('r',round(2.*i,1)) for i in range(40)]
S=S[k::n]; e=Emu('/tmp/w/snap.z64','h%d'%k); shutil.copy('/tmp/w/stub.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
def ph(s):
    a,t=s; p=photo(.617,1,-1.46,-.01,t,t)
    if a=='r': p=p[:0x50]+struct.pack('>I',struct.unpack('>I',p[0x50:0x54])[0]&~0x7ffff|(3<<13)|27)+p[0x54:]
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
        s=S[st['i']]
        OUT[s]=([(q[0],f(q[1]),[z[3] for z in q[1]]) for q in g[1:]] if s[1] in(0,136.,200.) or s[0]=='r' and s[1]<5 else [(g[-2][0],f(g[-2][1]),[z[3] for z in g[-2][1]])],r1,len(g),[o_ for o_ in o if o_[0]=='rm'][:0])
        if st['i']==0: OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P)
        st['i']+=1
        if st['i']>=len(S): e.stop()
        else: feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/hv%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
if k==0:
    for s,v in list(OUT.items())[:4]:
        if s!='terrain': print(s,v[2],[(hex(q[0]),q[1].shape,q[1].reshape(-1,3).min(0).round(),q[1].reshape(-1,3).max(0).round()) for q in v[0]],v[1]['clr'][:3])
