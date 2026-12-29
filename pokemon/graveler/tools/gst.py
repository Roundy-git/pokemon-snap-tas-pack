from gdg import *; from emu import Emu; from gbi import *; import shutil,time
k,n=int(sys.argv[1]),int(sys.argv[2])
S=[(5,.6*i) for i in range(45)]+[(6,.6*i) for i in range(45)]
S=S[k::n]; e=Emu('/tmp/w/snap.z64','sc%d'%k); shutil.copy('/tmp/w/stubv.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
P3=[getpk(B0,i) for i in GR]; EJ=struct.unpack('>3f',B0[8:20]); AJ=struct.unpack('>3f',B0[20:32])
def feed():
    a,t=S[st['i']]; d=[AJ[i]-EJ[i] for i in range(3)]
    p=photoE(EJ,math.atan2(d[0],d[2]),math.asin(d[1]/20),[(a,t)+tuple(q[1:4])+(q[4],) for q in P3])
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
        OUT[S[st['i']]]=(f(g[1][1]),r1,[len(x[1]) for x in g])
        if st['i']==0: OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]],P,[ (f(x[1]),[q[3] for q in x[1]]) for x in g])
        e.mem[e.mem==0x800ae8f8]=0; st['i']+=1
        if st['i']>=len(S): e.stop(); return
        feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/tmp/w/gst%d.p'%k,'wb'))
for q,v in list(OUT.items())[:4]: 
    if q!='terrain': print(q,v[0].shape,v[1]['score'],v[1]['clr'][:5],v[2],v[0].min((0,1)),v[0].max((0,1)))
print(len(OUT),time.time()-t0)
