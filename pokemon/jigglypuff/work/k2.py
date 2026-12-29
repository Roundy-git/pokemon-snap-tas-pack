# throw at a stage dancer from r-state; report animation, path and singer afterwards
from jp import *
who=int(sys.argv[1]); st0=sys.argv[2]; lo,hi,want=map(int,sys.argv[3].split(',')); btn=sys.argv[4]; tag=sys.argv[5]
R=pickle.load(open('st/track.p','rb')); ks=sorted(R)
def pos(T):
    T=min(max(T,ks[0]),ks[-1]); a=max(k for k in ks if k<=T); p=[m for m in R[a][0] if m[1]==who][0][4]; 
    b=min([k for k in ks if k>T],default=a); q=[m for m in R[b][0] if m[1]==who][0][4]; u=(T-a)/max(b-a,1); return [p[i]+(q[i]-p[i])*u for i in range(3)]
def targ(t): p=pos(t+1); return (p[0],p[1]+50,p[2],58.)
g=JG('k'+tag,75); g.load(st0); h=ridethrow(g,btn,targ,lo,hi,want,seed=int(tag[-1]),secs=18,fl=(15,80)); print('pred',h,'T',g.T(),'miss',getattr(plan,'miss',0),round(g.z.m,3))
if h:
    last={}; H=[]
    while g.T()<4985 and time.time()-T0<68 if 'T0' in globals() else g.T()<4900:
        g.step('')
        for m in g.jm():
            if m[0]==39:
                if last.get(m[1])!=m[2]: last[m[1]]=m[2]; print(g.T(),m[1],m[2],round(m[3],1),[round(v) for v in m[4]],round(m[5],2),flush=True)
                if m[1]==who: H.append((g.T(),m[2],m[3],m[4],m[5]))
    pickle.dump((h,H),open('st/hit_%s.p'%tag,'wb'))
    for x in H[::14]:
        r=min(ks,key=lambda k:abs(k-x[0])); print(x[0],x[1],round(x[2],1),[round(v) for v in x[3]],'unhit',[round(v) for v in pos(x[0])])
g.e.close()
