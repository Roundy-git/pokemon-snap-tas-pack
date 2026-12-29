# full run: args tag state script(list of (frame, act...)) ; override vel. logs states, dumps photo+checkpoint
from r3 import *
NM={0x2c1c:'idle',0x2c30:'look',0x2c44:'turn',0x2c58:'walk',0x2c6c:'hit',0x2c80:'eat',0x2c94:'STRETCH'}
def run(g,s0,mod={},ov={},end=4912,trace=True,save=None,seed=None):
    """mod: frame->(btn,x,y) replacement; ov: throw frame->(vx,vy,vz)"""
    e=g.e; e.load('/srv/bz/w/'+s0[0]+'.st'); pr={}; out=[]; F=None
    for i in range(s0[1],end):
        I=mod.get(i,IN[i]); e.step(*I)
        if seed and i==seed[0]: e.ev('memory.write_u32_be(0x40F40,%d) return 1'%seed[1])
        for T,v in ov.items():
            if T<i<T+6:
                q=items(g)
                if q and not F: n=q[-1]; [g.wf(n[1]+8+4*j,v[j]) for j in range(3)]; F=1
        if i%2==0:
            for nm,m in(('back',far(g)),('main',near(g))):
                w=struct.unpack('>72I',e.rd(m[2],0x120)); hd=[v&0xffff for v in w if 0x802E2C00<=v<0x802E2CA8]
                y=e.rf(m[3]+4+28)%6.2832; p=struct.unpack('>3f',e.rd(m[3]+8,12)); k=NM.get(hd[0] if hd else 0,'?')
                if pr.get(nm)!=k: out.append((i,nm,k,round(y,2),round(p[0]),round(p[2])))
                pr[nm]=k; L=(i,nm,k,round(y,3),round(p[0],1),round(p[2],1),round(e.rf(m[1]+0x4c),1))
                if i>=end-2: out.append(L)
        if save and i in save: e.save('/srv/bz/w/%s_%d.st'%(save[i],i))
    ph=g.photo(); out.append(('q',round(e.rf(0x80366BA4)+g.org()[1],4)))
    if trace: print(out,flush=True)
    return out,ph
