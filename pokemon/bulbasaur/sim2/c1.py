import sys,glob,pickle; sys.path[:0]=['/srv/sim/s','/srv/bz/score']
from lib import *; from search import *; from score import prun
B=[];N=[]
for f in sorted(glob.glob('/srv/bb/shots/*.p')):
    d=pickle.load(open(f,'rb')); b=d[3]
    if isinstance(b,bytes) and len(b)==0x3a0: B.append(b);N.append(f.split('/')[-1])
G=prun(B)
L=[(q['id'],q['anim'],q['time']) for b in B for q in mons_of(b)]
print(view_of(B[0])[2:], [ (q['id'],q['anim'],q['time'],q['pose'],q['spec']) for q in mons_of(B[1])])
terrains([(view_of(r)[2],view_of(r)[3],view_of(r)[0]) for r in B]); poses(L,3)
for n,r,g in zip(N,B,G):
    e,a,l,b,lk=view_of(r); s,m=compose(l,b,mons_of(r),e); m.lock=int(lk); q=fast(s,e,a,m); z=best_aim(s,m,e,seeds=[angles(e,a)])
    print(n,'game',g['score'],'sim',q.total,'best aim',z[0],list(q.clr)[:3],list(q.tot)[:3],g['clr'][:3],g['tot'][:3],[(k['anim'],round(k['time'],1)) for k in mons_of(r)][:4],'block',b,'eye',e.round())
