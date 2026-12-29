# sweep: tag state frame N "[(yawoff,elev)..]"
from rp import *
import time,math
def items(g):
    e=g.e; r=[]; o=e.w(0x8004A9F8)
    while o>>24==0x80:
        ud=e.w(o+0x58); d=e.w(o+0x48)
        if ud>>24==0x80 and d>>24==0x80: r.append((o,ud,struct.unpack('>3f',e.rd(ud+0x20,12)),struct.unpack('>BB',e.rd(ud,2)),struct.unpack('>3f',e.rd(ud+8,12))))
        o=e.w(o+4)
    return r
def far(g): return min((m for m in g.mons() if m[0]==80),key=lambda m:g.pos(m)[2])
def near(g): return max((m for m in g.mons() if m[0]==80),key=lambda m:g.pos(m)[2])
if __name__=='__main__':
    tag=sys.argv[1]; s0=int(sys.argv[2]); T=int(sys.argv[3]); V=eval(sys.argv[4]); t0=time.time()
    g=H(tag); e=g.e; e.load('/srv/bz/w/pl_%d.st'%s0)
    for i in range(s0,T): e.step(*IN[i])
    e.save('/srv/bz/w/s_%s.st'%tag)
    for a,el in V:
        if time.time()-t0>50: break
        e.load('/srv/bz/w/s_%s.st'%tag); I=IN[T]; e.step(I[0].replace('R','')+' A',I[1],I[2]); 
        for k in range(1,4):
            e.step(*IN[T+k]); q=items(g)
            if q: break
        n=q[-1]; b=far(g); m=near(g); bp=struct.unpack('>3f',e.rd(b[3]+8,12)); ey=struct.unpack('>3f',e.rd(e.w(0x80382C30)+0x3c,12))
        tx,tz=bp[0]+100*math.sin(3.93),bp[2]+100*math.cos(3.93); th=math.atan2(tx-ey[0],tz-ey[2])+a; v=(50*math.cos(el)*math.sin(th),50*math.sin(el),50*math.cos(el)*math.cos(th))
        if a!=99:
            for j in range(3): g.wf(n[1]+8+4*j,v[j])
        r=[]; rest=None; ty=None
        for j in range(k+1,240):
            I=IN[T+j]; e.step(I[0].replace('A',''),I[1],I[2])
            if j%6==0:
                w=[x for x in items(g) if x[0]==n[0]]
                if w and rest is None and w[0][3][1]!=0 and max(abs(c) for c in w[0][4])<.01: rest=(j,[round(c) for c in w[0][2]],w[0][3])
                y=round(e.rf(b[3]+4+28)%6.2832,2); p=struct.unpack('>3f',e.rd(b[3]+8,12)); s=(y,round(p[0]),round(p[2]),e.w(b[2]+0x8c)&0xf000)
                if not r or r[-1][1][:3]!=s[:3]: r.append((T+j,s))
                if not w or (rest and j>rest[0]+75): break
        print(a,round(el,2),'from',[round(c) for c in ey],'want',round(tx),round(tz),'rest',rest,w and [round(c) for c in w[0][2]],r[:2],r[-3:],flush=True)
    e.close()
