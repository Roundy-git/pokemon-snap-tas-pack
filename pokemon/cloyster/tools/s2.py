from B import *
w=int(sys.argv[1]); base=sys.argv[2]; Ls=[int(x) for x in sys.argv[3].split(',')]; lim=float(sys.argv[4]); g=G('w%d'%w,300); t0=time.time()
J=[(L,s) for s in range(0,30) for L in Ls][w::3]
for L,s in J:
    if time.time()-t0>lim: break
    g.load(base); ev0=pickle.load(open('st/%s.p'%base,'rb'))[2]; g.ev=dict(ev0); i=0
    while True:
        g.step('' if s<=i<s+L else 'R'); i+=1; g.watch()
        if 2 in g.ev and g.ev[2][1]!=91: break
        if 3 in g.ev or i>450: break
    a=[g.ev.get(k,(0,0))[:2] for k in(1,2,3)]; print(L,s,'k12',a[1][0]-a[0][0],'k23',a[2][0]-a[1][0] if a[2][0] else '-',[x[1] for x in a],[g.ev[k][3] for k in sorted(g.ev)],round(time.time()-t0),flush=True)
    if a[2][1]==91: g.save('B3_%s_%d_%d'%(base[3:],L,s))
g.e.close()
