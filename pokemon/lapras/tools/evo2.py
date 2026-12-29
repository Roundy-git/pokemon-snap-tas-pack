from aimg import *; import time
def cont(r):
    c=[min(x,768) for x in r['clr'][:3]]; t=r['tot'][:3]
    v=[(200+800*(a-4)/764)*min(1,a/b) if a>=4 and b>0 else 0 for a,b in zip(c,t)]
    return -1 if r['pic'][0]==0 or r['score']<3000 else r['score']+0.0
rnd=random.Random(int(sys.argv[4])); lim=float(sys.argv[5]); T0=time.time(); ks=[38,40,42,44,46,50,52,54]; B={k:base(O[k][3]) for k in O}; pop=[]; top=0
def rq(): return (rnd.choice(ks),rnd.uniform(-.10,.045),rnd.uniform(-.09,.07))
def mu(q): s=rnd.choice([.006,.0015,.0005]); return (q[0] if rnd.random()<.9 else rnd.choice(ks),q[1]+rnd.gauss(0,s),q[2]+rnd.gauss(0,s))
g=0
while time.time()-T0<lim:
    Q=[rq() for _ in range(900)] if g==0 else [mu(rnd.choice(pop[:70])[1]) for _ in range(330)]+[rq() for _ in range(70)]
    R=prun([mod(O[k][3],B[k][0]+y,B[k][1]+p) for k,y,p in Q],n=2); g+=1
    pop+=[(r['score']+(r['clr'][0]*800/764*2%20)*.4 if r['score']>3000 else -1,q,r['score'],r['same'],r['clr'][0],r['tot'][0]) for q,r in zip(Q,R)]; pop.sort(key=lambda x:-x[0]); pop=pop[:500]
    print(g,round(pop[0][0]),max(p[2] for p in pop),round(time.time()-T0),flush=True); pickle.dump(pop,open('evo2_%s.p'%sys.argv[4],'wb'))
