from pg import *
mode=sys.argv[1]; e=Biz('in'+mode,secs=60); tr={}; names={0x8020a9e8:'a',0x8020c838:'c',0x8020e6b8:'e'}; Lg=[]; last=None; s0=None
def hdrs():
    r={}
    if e.w(0x8004A9F4)>>24!=0x80: return r
    for p in pokes(e,(16,)): r[p['obj']]=p
    return r
for i in range(110): e.step()
for i in range(3): e.step('A')
for i in range(5): e.step()
for i in range(3): e.step('A')
t0=time.time()
while e.n<1000 and time.time()-t0<48:
    b=''
    if mode[0]=='s' and e.n>=int(mode[1:]) and e.n<int(mode[1:])+300 and not tr and e.n%8<2: b='A'
    if mode[0]=='t' and e.n>=int(mode[1:]) and e.n<int(mode[1:])+300 and not tr and e.n%8<2: b='Start'
    e.step(b)
    if e.n%2: continue
    c=e.w(0x80382C30); E=[round(x) for x in cam(e)[0]] if c>>24==0x80 else None
    h=hdrs()
    for o,p in h.items():
        k=names.get(o,hex(o))
        if k not in tr and p['hdr']==0x802ccfc0: tr[k]=(e.n,tick(e),E)
    if E and (last is None or abs(E[2]-last[2])>150): Lg.append((e.n,tick(e),E))
    last=E or last
    if e.n in (250,350,420,500): e.shot('/srv/bz/w/in_%s_%d.png'%(mode,e.n))
print(mode,e.n,'jumps',Lg[:10],'trig',tr,'end cam',last,'inputs off',e.n); e.close()
