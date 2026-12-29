from B import *
w=int(sys.argv[1]); J=[(b,L) for L in eval(sys.argv[3]) for b in sys.argv[2].split(',')][w::3]; g=G('w%d'%w,112); t0=time.time()
for b,L in J:
    if time.time()-t0>float(sys.argv[4]): print('left',b,L); break
    g.load('B1_'+b); g.ev=dict(pickle.load(open('st/B1_%s.p'%b,'rb'))[2]); i=0
    while 3 not in g.ev and i<450:
        g.step('' if i<L else 'R'); i+=1
        if i>120: g.watch()
        if 2 in g.ev and g.ev[2][1]!=91: break
    a=[g.ev.get(k,(0,0))[:2] for k in(1,2,3)]; print(b,L,a[1][0]-a[0][0],a[2][0]-a[1][0],[x[1] for x in a],[(g.T,)+g.q()],[(v[0],v[3]) for v in g.ev.values()][1:],round(time.time()-t0),flush=True)
    if a[2][1]==91==a[1][1]: g.save('C3_%s_%d'%(b,L))
g.e.close()
