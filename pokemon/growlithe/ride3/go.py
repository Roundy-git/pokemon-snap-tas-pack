# go.py state plan out : play a plan in the game, compare, record body centres
from feed import *
n,f,o=sys.argv[1:4]; r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,*r[1:]); ZS=[cpw(w)]
for u in L: q=cpw(ZS[-1]); wstep(q,*u); ZS.append(q)
g=G('go'+o,100); g.load(n); t0=time.time(); i=0; T={}; SQ=[]
_s=g.step
def st2(b='',x=0,y=0):
    k=_s(b,x,y); SQ.append((g.z.t,round(g.last,2),[(AK.get(m['an']),round(m['at'],2),round(m['x']-OFFW[5][0],1),round(m['z']-OFFW[5][1],1)) for m in mons3(g)]))
    for m in mons3(g):
        dx,dy,dz=[m['cx'][q]-m['loc'][q] for q in range(3)]; s,c=math.sin(m['yaw']),math.cos(m['yaw']); T.setdefault((AK.get(m['an']),round(m['at'],2)),[]).append((round(dx*c-dz*s,2),round(dy,2),round(dx*s+dz*c,2)))
    return k
g.step=st2
while i<len(L) and time.time()-t0<85:
    m=min(len(L),i+40); ZE,j,note=feed(g,ZS[i],L[i:m],o,40); i+=j; a,b=dsc(ZS[i]),gsc(g)
    print(i,round(time.time()-t0),[(p[0]-q[0],p[1]-q[1],p[3],q[3],round(p[4]-q[4],1),p[5],q[5]) for p,q in zip(a,b)],[x for x in note if len(x)==3 and x[1]=='throw'],flush=True)
    if j<m-(i-j): print('stopped',note[-3:]); break
g.save(o); pickle.dump((SQ,[bytes(z) for z in ZS]),open('seq_%s.p'%o,'wb')); pickle.dump(T,open('coll_%s.p'%o,'wb')); print('left',len(L)-i,g.z.m); g.e.close()
