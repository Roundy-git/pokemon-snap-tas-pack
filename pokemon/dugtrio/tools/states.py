from dg import *; from emu import Emu; from gbi import *; import shutil,time
k,n=int(sys.argv[1]),int(sys.argv[2])
S=[(0,.65*i) for i in range(32)]+[(3,.7*i) for i in range(36)]+[(1,.7*i) for i in range(100)]
S=S[k::n]; e=Emu('/tmp/w/snap.z64','sc%d'%k); shutil.copy('/tmp/w/stub.st',e.R+'state/'); st=dict(i=0,got=None,cnt=0); OUT={}; t0=time.time()
def feed():
    a,t=S[st['i']]; e.wr(0x80510000,photo(3.9098,.0941,2.2773,-.1051,a,t)); e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,1); st['got']=None; st['f']=e.f
def cb(e):
    if e.f==5: e.load('stub.st')
    if e.f==12: e.mem[:]=np.where((e.mem==0x800ae8f8),0,e.mem); feed(); return
    if e.f<=12: return
    if st['got'] is None:
        i=np.where(e.mem==0x800ae8f8)[0]
        if len(i): st['got']=(e.mem.copy(),4*int(i[0])-4-0x18)
    if e.w(0x80500008)==1 and st['got'] is not None:
        r,a=st['got']; o,P=walk(r,a); g=groups(o); r1=parse(e.rd(0x80680000,0x180))
        f=lambda t: np.array([[v[:3] for v in q[:3]] for q in t],'f4')
        OUT[S[st['i']]]=(f(g[1][1]),r1,f(g[9-2][1]) if st['i']<2 else None,len(g))
        if st['i']==0: OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P,f(g[-1][1]),[q[3] for q in g[-1][1]])
        e.mem[e.mem==0x800ae8f8]=0
        st['i']+=1
        if st['i']>=len(S): e.stop(); return
        feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/states%d.p'%k,'wb')); print(len(OUT),time.time()-t0,{k:(v[0].shape,v[1]['clr'][0]) for k,v in list(OUT.items())[:3] if k!='terrain'})
