from B import *
J=[tuple(map(int,x.split(','))) for x in sys.argv[2].split(';')]; w=int(sys.argv[1]); g=G('w%d'%w,300); base='B1_70_7'
for L,b in J[w::3]:
    g.load(base); g.ev=dict(pickle.load(open('st/%s.p'%base,'rb'))[2]); i=0; n2=None
    while 3 not in g.ev and i<450:
        r='R'
        if i<L: r=''
        if n2 is not None and i<n2+b: r=''
        g.step(r); i+=1; g.watch()
        if 2 in g.ev and n2 is None: n2=i
    a=[g.ev.get(k,(0,0))[:2] for k in(1,2,3)]; print(L,b,'k12',a[1][0]-a[0][0],'k23',a[2][0]-a[1][0],[x[1] for x in a],[g.ev[k][3] for k in sorted(g.ev)],flush=True)
    if a[2][1]==91==a[1][1]: g.save('B3_%d_%d'%(L,b))
g.e.close()
