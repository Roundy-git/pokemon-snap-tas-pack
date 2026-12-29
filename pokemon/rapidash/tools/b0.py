from rl import *
# from r286: tap pattern phase g; print when course appears and when an item appears for press at step ta
for_=[int(x) for x in sys.argv[2:]]
e=Biz('b0'+sys.argv[1],secs=60); e.step()
for ta in for_:
    e.load('/srv/bz/w/r286.State'); s=[]; T0=None
    for n in range(60):
        o=off(e); T=e.w(0x80040CF4)
        if o and T0 is None: T0=n
        b='A' if (o is None and n in(0,1)) or (o and n-T0 in (ta,ta+1)) else ''
        e.step(b); s.append((T,bool(o),b,len(items(e)) if off(e) else -1))
    k=next((i for i,x in enumerate(s) if x[3]>0),None); print(ta,'T0 at',T0,s[T0-2:T0+3] if T0 else s[:12],'item at',k and s[k][0],k and k-T0,flush=True)
e.save('/srv/bz/w/b0.State'); e.close()
