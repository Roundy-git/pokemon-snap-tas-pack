from luck import *
import random
w=int(sys.argv[1]); src=sys.argv[2]; who=sys.argv[3]; lo,hi=int(sys.argv[4]),int(sys.argv[5]); out=sys.argv[6]; dr=int(sys.argv[7]); back=int(sys.argv[8]); hold=sys.argv[9]; seed=int(sys.argv[10]); base='R' if hold=='R' else ''
random.seed(seed*10+w); t0=time.time(); r=Run('l%d'%w,115); pre='/srv/bz/w/%s_pre%d.State'%(out,w); r.load(src)
for i in range(dr-back): r.step(base)
r.save(pre); got=[]; best=(9999,)
while time.time()-t0<100:
    r.load(pre); m=random.choice((1,2,2,3)); T=set(); 
    for _ in range(m): o=random.randrange(0,back-4); T|=set(range(o,o+random.choice((1,2,3,5,8))))
    n=0
    while n<back+70:
        r.step(('' if base else 'R') if n in T else base); n+=1
        if n>back-14 and n%2==0 and not r.abc().get(who,dict(hov=True))['hov']: break
    v=r.abc()
    while who not in v: r.step(base); v=r.abc()
    c=v[who]['c']; got.append(c); d=0 if lo<=c<=hi else min(abs(c-lo),abs(c-hi))
    if d<best[0]: best=(d,c,sorted(T))
    if d==0:
        f='/srv/bz/w/%s_%d_%d.State'%(out,seed,w); r.save(f); print('GOOD',f,c,sorted(T),{z:(round(q['q'],4),q['hov'],q['c']) for z,q in v.items()},'cart',r.blk(),cart(r.e)[0],flush=True); break
print(len(got),'tries',len(set(got)),'different, best',best[:2],sorted(set(got))); r.e.close()
