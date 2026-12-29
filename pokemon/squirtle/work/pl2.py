import sys; sys.argv=['x','1']
from pl import *
import evq
E_=np.load('/mnt/project-files/pokemon/squirtle/work/wr.bin') if 0 else None
q=pickle.load(open(W+'c_p_Pa4_-1_32.p','rb'))[1]; c=q[1] if isinstance(q[1],dict) else q[2]
print(c); r=sc(c); print(r.total,r.size,r.posepts,r.same,list(r.clr)[:4],list(r.tot)[:4],r.idx)
P=c['p']; print('sep',[(i,j,round(math.dist(P[i],P[j]))) for i in range(4) for j in range(i)],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in P])
class T: pass
s0=None
def withapple(c,ap):
    s,m=build(c); z=T(); a=T(); a.state=2; a.kind=0xA3; a.pos=(ap[0],gh(*ap,1)+8,ap[1]); z.it=[a]; s={k:v for k,v in s.items() if not k.startswith('_')}
    if 'seg' not in s: s['seg']=segs(s) if 'segs' in globals() else None
    apples(s,z); prep(s); return fast(s,c['eye'],at_of(c['eye'],*c['v']),m).total
import ph
globals()['segs']=getattr(ph,'segs',None) or getattr(lib,'segs',None)
cx=(sum(p[0] for p in P)/4,sum(p[1] for p in P)/4)
try: print('apple in the middle',withapple(c,cx),'found',c.get('ap'),withapple(c,c['ap']) if c.get('ap') else '')
except Exception as e: print(repr(e))
w=ldb(open('st/pa.wb','rb').read()); print('pa m',w.c.blk+w.c.m,'eye',list(w.c.eye),dsc(w))
import copy
best=[]; z=cpw(w); last=None
for k in range(4000):
    wstep(z,0,0,0); d=math.dist((z.c.eye[0],z.c.eye[2]),(c['eye'][0],c['eye'][2]))
    if last is None or d<last[0]: last=(d,k,z.c.blk+z.c.m)
    if k>400: break
print('closest cart (undelayed)',last)
