# r2.py state planfile k tag : ride a plan from a state, compare Pokemon at checkpoints
from feed import *
n,f,k,tag=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; r=pickle.load(open(f,'rb')); r=r[k] if isinstance(r,list) else r
w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,r[1],r[2],r[3]); g=G('r2'+tag,100); g.load(n); W0=w; t0=time.time(); i0=0
ZS=[cpw(w)]
for u in L: q=cpw(ZS[-1]); wstep(q,*u); ZS.append(q)
i=0
while i<len(L) and time.time()-t0<80:
    m=min(len(L),i+60); ZE,j,note=feed(g,ZS[i],L[i:m]+[],tag,40); i+=j
    print(i,round(time.time()-t0),[x for x in note if len(x)==3 and x[1]=='throw'],'\n  sim ',dsc(ZS[i]),'\n  game',gsc(g),flush=True)
    if j<m-(i-j): print('stopped',note[-2:]); break
g.save(tag); g.e.close()
