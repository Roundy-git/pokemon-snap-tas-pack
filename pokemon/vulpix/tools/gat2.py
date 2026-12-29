# gat2.py world seed secs depth : bring all three to one apple
from an import *
def tgt(z,v):
    o=OFFW[z.c.blk]
    for j in range(8):
        if z.id[j]==v.tg and z.it[j].state>0: return (z.it[j].pos[0]+o[0],z.it[j].pos[2]+o[1])
    return None
def ev(z0,s0):
    z=cpw(z0); run(z,[(0,70,0,0)]); P=[]; pen=0
    for v in z.v:
        t=tgt(z,v) if v.st in(APP,EAT) else None
        if t is None: t=(v.x+OFFW[z.c.blk][0],v.z+OFFW[z.c.blk][1]); pen+=150
        P.append(t)
    d=max(math.dist(P[i],P[j]) for i,j in((0,1),(0,2),(1,2))); ok=d<20 and pen==0
    if ok:
        for _ in range(25):
            run(z,[(0,10,0,0)])
            if all(v.st==EAT for v in z.v): break
        else: ok=0
        if len({v.tg for v in z.v})>1: ok=0
    c=(sum(p[0] for p in P)/3,sum(p[1] for p in P)/3); e=W(z.c)
    return d+pen+.2*(z.step-s0)+100*z.nrand,ok,c,z,math.hypot(e[0]-c[0],e[2]-c[1])
if __name__=='__main__':
    wf,seed,secs,D=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); w=ldw(wf); w.nrand=0; rg=random.Random(seed); beam=[(0,w,[])]; O={}
    for d in range(D):
        C_=[]; te=time.time()+secs/D; loc={}
        while time.time()<te:
            for bi,(s,z0,h) in enumerate(beam):
                l=loc.setdefault(bi,[])
                if l and rg.random()<.7:
                    a=list(rg.choice(l)[1]); s_=rg.choice([2,5,12]); a[2]=max(-80,min(80,int(a[2]+rg.gauss(0,s_)))); a[3]=max(-80,min(80,int(a[3]+rg.gauss(0,s_)))); a[1]=max(10,min(75,int(a[1]+rg.gauss(0,3)))); a[6]=max(0,min(200,int(a[6]+rg.gauss(0,s_)))); a=tuple(a)
                else: a=(rg.choice([0,0,0,0,1,2]),rg.randint(12,75),rg.randint(-80,80),rg.randint(-80,80),0x8000,int(rg.random()<.2),rg.choice([0,0,rg.randint(0,120)]))
                z=cpw(z0)
                if not AL.doact(co.c,C.byref(z),C.byref(Act(*a))) or z.c.blk+z.c.m>3.1: continue
                e=ev(z,w.step); l.append((e[0],a)); l.sort(key=lambda t:t[0]); del l[6:]
                if e[1]:
                    kk=(round(e[2][0]/60),round(e[2][1]/60)); 
                    if e[4]>float(os.environ.get("MD","380")) and (kk not in O or e[3].step<O[kk][0]): O[kk]=(e[3].step,h+[a],[round(x) for x in e[2]],q(e[3]),e[3].nrand,round(e[4]))
                C_.append((e[0],z,h+[a]))
            if len(C_)>3000: C_.sort(key=lambda t:t[0]); del C_[200:]
        C_.sort(key=lambda t:t[0]); beam=[]; cnt={}
        for c in C_:
            k=str(c[2][:-1])
            if cnt.get(k,0)<4: cnt[k]=cnt.get(k,0)+1; beam.append(c)
            if len(beam)==10: break
        print(seed,d,round(beam[0][0]),len(O),flush=True)
    pickle.dump(O,open('gat2_%s_%d.p'%(wf[2:-2],seed),'wb'))
    for v in sorted(O.values(),key=lambda v:v[0]-w.step+v[4]*100)[:8]: print(v[0]-w.step,*v[1:])
