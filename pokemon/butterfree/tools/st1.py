from luck import *
w=int(sys.argv[1]); t0=time.time(); r=Run('l%d'%w,115); base=pickle.load(open('/srv/bz/bfw/log_b2.p','rb')); print(len(base)); k=w
while time.time()-t0<85:
    r.start('/srv/bz/w/bfR_b2.State',base); off=10+12*(k%15); ln=1+k//15; n=0
    while r.blk()!=3 and n<400: r.step('' if off<=n<off+ln else 'R'); n+=1
    for i in range(4): r.step('R')
    a=r.abc(); c={x:a[x]['c'] for x in a}; good='A' in c and 420<=c['A']<=655 and 205<=c['B']<=655
    print(k,'entry',n,c,'GOOD' if good else '',flush=True)
    if good: r.save('/srv/bz/w/bfs1_%d.State'%k)
    k+=4
r.e.close()
