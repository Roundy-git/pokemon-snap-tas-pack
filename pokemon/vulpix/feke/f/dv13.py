# dv13.py state : ride the next throw from state (plan in /tmp/state.p of the NEXT state) and print the first steps where game and simulator differ
import sys; from take2 import *
tag,k=sys.argv[1],int(sys.argv[2]); W=W3(); q=open('/tmp/%s_s%d.wb'%(tag,k),'rb').read(); C.memmove(C.byref(W),q,C.sizeof(W)); v=pickle.load(open('/tmp/%s_s%d.p'%(tag,k+1),'rb')); v0=pickle.load(open('/tmp/%s_s%d.p'%(tag,k),'rb'))
a=v[1][0]; L,_=lst(W,[a],[(0,0,0)]*v[4]); g=G('dv%d'%os.getpid()); g.load('%s_s%d'%(tag,k)); LOG=[]; o=g.step
def st2(b,x,y):
    n=o(b,x,y); of=OFFW[g.z.blk]; LOG.append((n,g.z.t,round(g.last,3),[(m['x']-of[0],m['z']-of[1],ANN[m['an']],m['at'],m['pd'],m['tg']) for m in g.mons()],[(t['id'],t['st'],[round(t['p'][0]-of[0],1),round(t['p'][1],1),round(t['p'][2]-of[1],1)]) for t in g.items()])); return n
g.step=st2; ZE,i,note=feed(g,W,L,'dv%d'%os.getpid()); print(a,i,len(L),note); g.e.close(); T={z.c.t:j for j,z in enumerate(ZE)}
AT_=[set(),set(),set()]; pr=0
for n,t,e,M,I in LOG:
    j=T.get(t)
    if j is None: continue
    z=ZE[j]; D=[(round(math.hypot(m[0]-x.x,m[1]-x.z),1),m[2],round(m[3],1),SN[x.st],round(x.at,1)) for m,x in zip(M,z.v)]
    bad=[d for d in D if abs((d[2]-d[4]))>.3]
    if (n==0 or len(bad)<3) and bad and pr<8: pr+=1; print('step',j,'n',n,e,D,'pd',[round(m[4]) for m in M],[round(x.pd) for x in z.v],'items',[x for x in I if x[1]==1],'sim',[(z.it[x].kind,z.id[x],[round(c,1) for c in z.it[x].pos]) for x in range(8) if z.it[x].state==1],'cmd',[(x.cmd,x.csrc,x.ap,x.tg) for x in z.v])
for j in range(1,len(ZE)):
    for x in range(3):
        if ZE[j].v[x].st!=ZE[j-1].v[x].st: print('sim change',j,'V%d'%(x+1),SN[ZE[j-1].v[x].st],'->',SN[ZE[j].v[x].st])
