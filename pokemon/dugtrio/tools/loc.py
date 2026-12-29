# small variations of the base inputs, real inputs from s1122p. args seed secs base out
import dg; from dg import *; from bot import *; import shutil
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd); I0=pickle.load(open(sys.argv[3],'rb'))
e=Emu('/tmp/w/snap.z64','lo%d'%sd); shutil.copy('/tmp/w/s1122p.st',e.R+'state/'); PH=0x800B0598; b=Bot(e); st={}; R=[]; t0=time.time(); base={}
sx=lambda v:((v>>16)&255)-(256 if (v>>16)&128 else 0)
sy=lambda v:((v>>24)&255)-(256 if (v>>24)&128 else 0)
def mk(v,x,y): return (v&0xffff)|((x&255)<<16)|((y&255)<<24)
def new():
    I=dict(I0)
    if base:
        for k in random.sample(range(133,142),random.randint(1,4)): I[k]=mk(I[k],max(6,min(80,sx(I[k])+random.randint(-5,5))),0)
        if random.random()<.6: I[149]=mk(I[149],sx(I[149]),sy(I[149])+random.randint(-2,2))
    st.clear(); st.update(k=0,I=I,dx=random.choice([0,0,0,1,-1,2])if base else 0); e.btn.value=0; e.load('s1122p.st')
def cb(e):
    if e.f==2: new(); return
    if e.f<3: return
    st['k']+=1; k=st['k']+2; I=st['I']
    if k==60: st['ph']=e.rd(PH,60*0x3a0)
    if k==157:
        y=b.view(snap(e))[0]
        if not base: base['y']=y
        x=14+int(round((y-base['y'])/6.25e-4))+st['dx']; I[157]=mk(I[157],x if abs(x)>=6 else 6,0)
    e.btn.value=I.get(k,0x1020)
    if k==171: S=snap(e); st['v']=(S['eye'],b.view(S))
    if k==179:
        n=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if n[i*0x3a0:(i+1)*0x3a0]!=st['ph'][i*0x3a0:(i+1)*0x3a0]]
        R.append((dict(I),st['v'],n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None))
        if time.time()-t0>TL: e.stop(); pickle.dump(R,open(sys.argv[4]+'%d.p'%sd,'wb'))
        else: new()
e.run(cb); print(len(R))
