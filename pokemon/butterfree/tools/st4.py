from luck import *
import random
# st4.py w src who endsteps(list, absolute step the flight ends) out back seed secs : try random R releases until the pick ends on a wanted step
w=int(sys.argv[1]); src=sys.argv[2]; who=sys.argv[3]; want=eval(sys.argv[4]); out=sys.argv[5]; back=int(sys.argv[6]); seed=int(sys.argv[7]); sec=float(sys.argv[8]); random.seed(seed*10+w); t0=time.time(); r=Run('l%d'%w,sec+12); got={}; seen=set()
while time.time()-t0<sec:
    r.load(src); m=random.choice((1,2,2,3)); T=set()
    for _ in range(m): o=random.randrange(0,back-4); T|=set(range(o,o+random.choice((1,2,3,5,8))))
    n=0
    while n<back+70:
        r.step('' if n in T else 'R'); n+=1
        if n>back-20 and n%2==0 and not r.abc().get(who,dict(hov=True))['hov']: break
    v=r.abc()
    while who not in v or v[who]['hov']: r.step('R'); v=r.abc()
    e=r.steps()+v[who]['c']; got[e]=got.get(e,0)+1
    if e in want and e not in seen:
        seen.add(e); f='/srv/bz/w/%s_%d.State'%(out,e); r.save(f); print('GOOD',f,sorted(T),{z:(round(q['q'],4),q['hov'],q['c']) for z,q in v.items()},'n',n,'%.4f'%cart(r.e)[0],flush=True)
        if who=='A' or len(seen)>3: break
print(w,sum(got.values()),'tries',sorted(got)); r.e.close()
