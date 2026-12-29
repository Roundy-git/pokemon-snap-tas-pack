import sys,shutil,time,pickle,struct; sys.path[:0]=['/srv/bz/bfw','/srv/bz/bfw/rt']
from opt import *; from emu import Emu; from gbi import *
k,n=int(sys.argv[1]),int(sys.argv[2]); S=[(a,t) for a in(0,1) for t in np.arange(0,100,.25)][k::n]
g0=pickle.load(open('/srv/bz/bfw/o1.p','rb'))[0][1]
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64','m%d'%k); shutil.copy('/tmp/w/emu/run_a/state/stub.st',e.R+'state/'); st=dict(i=0,got=None); OUT={}; t0=time.time()
def ph(s):
    g=dict(g0); g['A']=(g0['A'][0],0,s[0],float(s[1])); return photo(g)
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
        r,a=st['got']; o,PM=walk(r,a); g=groups(o); f=lambda t: np.array([[v[:3] for v in q[:3]] for q in t],'f4')
        if st['i']==0: print([(q[0],len(q[1])) for q in g],flush=True); OUT['terrain']=(f(g[0][1]),[q[3] for q in g[0][1]])
        OUT[S[st['i']]]=[f(g[1][1]),[q[3] for q in g[1][1]]]; st['i']==0 and OUT.__setitem__('Cref',(f(g[5][1]),PM))
        st['i']+=1
        if st['i']>=len(S): e.stop()
        else: feed()
    elif e.f>st['f']+60: print('timeout',S[st['i']]); st['i']+=1; feed() if st['i']<len(S) else e.stop()
e.run(cb); pickle.dump(OUT,open('/srv/bz/bfw/mesh%d.p'%k,'wb')); print(len(OUT),time.time()-t0)
