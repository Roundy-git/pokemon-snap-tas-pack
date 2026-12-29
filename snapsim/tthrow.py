from tcart import *
def tt(n):
    co=Course(open(f'/srv/bz/w/rec_{n}/o.start.ram','rb').read()); prev=[]; have=set(); out=[]
    for f,d in frames(n):
        r=parse(d); now=set()
        for k,p,q in r['items']:
            now.add(k)
            if k not in have and q[1]==1:
                v=struct.unpack('>3f',q[8:20]); best=(9e9,)
                R0=prev[-7:]+[r]
                for a in range(len(R0)):
                  for b in range(max(1,a-1),min(len(R0),a+2)):
                    # aim and cart speed of one frame, eye of the frame before
                    z=St(); z.te[:]=R0[a]['eye']; z.tgt[:]=R0[b]['tgt']; P1=struct.unpack('>3f',R0[b]['mv'][12:24]); P0=struct.unpack('>3f',R0[b-1]['mv'][12:24])
                    z.vel[:]=[x-y for x,y in zip(P1,P0)]; t=co.throw(z,q[0])
                    for m in range(8):
                        e=max(max(abs(t.pos[j]-p[j]) for j in range(3)),max(abs(t.vel[j]-v[j]) for j in range(3)))
                        if e<best[0]: best=(round(e,5),len(R0)-1-a,len(R0)-1-b,m)
                        co.itstep(r['blk'],t)
                out.append((f,'%x'%q[0])+best)
        have=now; prev.append(r); prev=prev[-9:]
    print('==',n,len(out),out[:40])
for n in sys.argv[1:]: tt(n)
