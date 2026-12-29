# dv.py planfile from to : simulator beside the game, step by step, Pokemon and items
import sys,sr2; sys.modules['sr']=sr2
from feed import *
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,*o[1:4]); ZS=[cpw(w)]
for u in L: q=cpw(ZS[-1]); wstep(q,*u); ZS.append(q)
g=G('dv',100); g.load(n); i=0; t0=time.time()
def it_(z): return [(z.id[k],hex(t.kind),t.state,round(t.pos[0]),round(t.pos[1]),round(t.pos[2])) for k,t in enumerate(z.it) if t.state>0]
while i<b and time.time()-t0<85:
    m=min(a if i<a else i+6,len(L)); ZE,j,note=feed(g,ZS[i],L[i:m],'dv',60); i+=j
    of=OFFW[g.z.blk]; print(i,'S',dsc(ZS[i]),it_(ZS[i]),'\n   G',gsc(g),[(hex(t['id']),t['st'],round(t['p'][0]-of[0]),round(t['p'][1]),round(t['p'][2]-of[1])) for t in g.items()],[x for x in note if len(x)==3 and x[1]=='throw'],flush=True)
    if j<1: print(note[-3:]); break
g.e.close()
