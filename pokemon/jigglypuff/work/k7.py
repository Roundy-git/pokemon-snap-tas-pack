# exact hit on a stage dancer: k5.py who state want tag start_seed ; saves after the throw and reports the dance time at the photo
from jp import *
RAD=float(os.environ.get("RAD","45"))
who=int(sys.argv[1]); st0=sys.argv[2]; want=int(sys.argv[3]); tag=sys.argv[4]; sd=int(sys.argv[5]); T0=time.time(); trk=sys.argv[6] if len(sys.argv)>6 else 'track2'
R=pickle.load(open('st/%s.p'%trk,'rb')); ks=sorted(R)
def pos(T):
    T=min(max(T,ks[0]),ks[-1]); a=max(k for k in ks if k<=T); p=[m for m in R[a][0] if m[1]==who][0][4]; b=min([k for k in ks if k>T],default=a); q=[m for m in R[b][0] if m[1]==who][0][4]; u=(T-a)/max(b-a,1); return [p[i]+(q[i]-p[i])*u for i in range(3)]
def targ(t): p=pos(t+1); return (p[0],p[1]+50,p[2],RAD)
g=JG('k'+tag,85); got=set()
while time.time()-T0<66:
    sd+=1; g.load(st0); h=ridethrow(g,'A',targ,want-3,want+3,want,seed=sd,secs=9,turn=(0,),fl=(15,80))
    if h is None: print(sd,'none',getattr(plan,'miss',0),flush=True); continue
    g.save('tmp'+tag); w=watch(g,who,'8ebd0',90,inp=lambda k:('',0,0)); print(sd,'pred',h,'hit',w,'p',round(g.z.m,3),flush=True)
    if w is None: continue
    while g.T()<4984: g.step('')
    m=[m for m in g.jm() if m[0]==39]; print('   at',g.T(),round(g.z.m,4),'di',g.z.di,[(x[1],x[2],round(x[3],1)) for x in m],'%.0fs'%(time.time()-T0),flush=True); t=[x for x in m if x[1]==who][0]
    k='%s_%s_%g'%(tag[0],w,round(t[3],1))
    g.load('tmp'+tag); g.save(k); print('   saved',k)
g.e.close()
