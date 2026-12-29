from take2 import *
import take2
st_,f=sys.argv[1:3]; d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); w.nrand=0; L,zs=lst(w,d['acts'],d['S']); g=G('d8%d'%os.getpid()); g.load(st_); LOG={}
o_=g.step
def st2(b,x,y):
    n=o_(b,x,y); of=OFFW[g.z.blk]
    if n and not int(os.environ.get("ALL","0")): LOG.pop(len(g.inp),0); return n
    LOG[len(g.inp)]=(g.z.t,[(m['x']-of[0],m['z']-of[1],ANN[m['an']],m['at'],m['tg']&0xffff,m['pd']) for m in g.mons()],[(hex(t['id']),t['st'],[t['p'][0]-of[0],t['p'][1],t['p'][2]-of[1]]) for t in g.items()]); return n
g.step=st2; ZE,i,note=feed(g,w,L,'d8%d'%os.getpid()); g.e.close(); T={z.c.t:k for k,z in enumerate(ZE)}; c=0; bad=set()
for q_ in sorted(LOG):
    t,M,I=LOG[q_]; k=T.get(t)
    if k is None or k<1 or k+1>=len(ZE): continue
    for j,m in enumerate(M):
        e=min(math.hypot(m[0]-ZE[k+a].v[j].x,m[1]-ZE[k+a].v[j].z) for a in(0,)); v=ZE[k].v[j]
        if e>.3 and c<8: 
            c+=1; print('step',k,'V%d'%(j+1),'off %.1f'%e,m[2],round(m[3],1),hex(m[4]),'pd',round(m[5]),'sim',SN[v.st],v.an,round(v.at,1),'pd',round(v.pd),'reached',v.reached,'tx',[(SN[ZE[k+a].v[j].st]) for a in(-3,-2,-1,1,2,3) if 0<=k+a<len(ZE)],'ev',list(ZE[k].ev)[:3],'items',[(a,b,[round(x) for x in p]) for a,b,p in I if b==1],'sim',[(ZE[k].it[x].kind,ZE[k].it[x].state,[round(y) for y in ZE[k].it[x].pos]) for x in range(8) if ZE[k].it[x].state==1])
print(note); print('last checked',max(T[LOG[x][0]] for x in LOG if LOG[x][0] in T)); print([(k,hex(u[0])) for k,u in enumerate(L) if u[0]&0xC000])
