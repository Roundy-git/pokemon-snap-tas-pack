from s2bot import *
b=SB('ps','r1N_2400.State',[],secs=60)
for f in ['r1N_%d'%k for k in range(2000,2801,200)]+['ca_t0','ca_t1','ca_t2','ca_t3']:
    try: b.load(f+'.State',[])
    except Exception as e: print(f,e); continue
    b.wait(3); s=b.st(); G=s['G']; q=pokes(b.e,(79,80))
    print(f,'T',s['T'],'m',round(s['m'],3),'cart',[round(v) for v in G],'dist S2 tgt',[round(math.hypot(G[0]-x,G[2]-z)) for x,z in((5492,-2446),(5519,-2690),(5491,-1908))],[(round(p['P'][0]+s['W'][0]),round(p['P'][2]+s['W'][2])) for p in q],flush=True)
b.e.close()
