from ph import *
SN={(t,k):s for f in sys.argv[1].split(',') for t,k,s in pickle.load(open(f,'rb'))}; Y0,P0=eval(sys.argv[4]); rng=np.random.RandomState(0)
for t in sys.argv[2].split(','):
    s=SN[t,int(sys.argv[3])]; A=[]; c=[(Y0,P0)]; w=.012
    for r in range(7):
        J=[(c[rng.randint(len(c))][0]+w*rng.randn(),c[rng.randint(len(c))][1]+w*.8*rng.randn()) for _ in range(110)]
        A+=[(o['score'],y,p,o['same'],o['clr'][:5]) for (y,p),o in zip(J,prun([rec(s,y,p,0x8d30) for y,p in J],n=4))]; A.sort(key=lambda a:-a[0]); c=[a[1:3] for a in A[:12]]; w=max(w*.7,.0015)
    print(t,'p%.4f'%s['p'],[(a[0],round(a[1],4),round(a[2],4)) for a in A[:4]],'n5850',sum(a[0]>=5850 for a in A),'n5840',sum(a[0]>=5840 for a in A),flush=True)
