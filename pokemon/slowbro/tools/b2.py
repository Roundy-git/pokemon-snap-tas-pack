from bz1 import *
tag,seeds=sys.argv[1],[int(a) for a in sys.argv[2:]]
g=G(tag); e=g.e; out={}
def st_name(m): return e.w(e.w(m[2]+0x60)+0x1c) if e.w(m[2]+0x60)>>24==0x80 else 0
import os
if not os.path.exists('/srv/bz/w/evB_%s.st'%tag):
    e.load('/srv/bz/w/n_4200.st'); e.step()
    O,_=g.org(); B=[m for m in g.mons() if m[0]==79]; print([g.pos(m) for m in B])
    m=min(B,key=lambda m:abs(g.pos(m)[2]+22.6)); g.wf(m[3]+8,(57.0-O[0])*100); g.wf(m[3]+16,(-17.0-O[2])*100)
    for i in range(1500):
        e.step()
        if i%10==0:
            q=[m for m in g.mons() if m[0]==80]
            if i%200==0: print(i,[(m[0],np_) for m in g.mons() for np_ in[tuple(round(v,1) for v in g.pos(m))] if m[0] in(79,80,603)],e.rf(0x80366BA4),flush=True)
            if q: print('evolved',i,g.pos(q[0]),e.rf(0x80366BA4),g.org()); break
    e.save('/srv/bz/w/evB_%s.st'%tag)
for sd in seeds:
    e.load('/srv/bz/w/evB_%s.st'%tag); 
    if sd: e.ev('memory.write_u32_be(0x40F40,%d) return 1'%sd)
    P=[]
    for i in range(3300):
        e.step()
        if i%6==0:
            q=[m for m in g.mons() if m[0]==80]
            if not q: P.append((i,None)); break
            m=q[0]; p=g.pos(m); P.append((i,p,e.w(m[2]+0x8c),e.w(m[1]+0x4c),e.w(m[2]+0x80),e.w(m[2]+0x94),e.rf(0x80366BA4)+g.org()[1],e.rf(m[2]+0x58),e.rf(m[3]+4+0x10+12)))
    out[sd]=P; print(sd,len(P),P[-1],[tuple(round(v,1) for v in p[1]) for p in P[::50] if p[1]],flush=True)
    pickle.dump(out,open('b2_%s.p'%tag,'wb'))
e.close()
