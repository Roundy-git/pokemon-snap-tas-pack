from oa import *
f,i=sys.argv[1],int(sys.argv[2]); V,R,H=pickle.load(open(f,'rb')); b=R[i]; rng=np.random.RandomState(0); T=time.time(); A=[]
E=struct.unpack('>6f',b[8:32]); c=[(math.atan2(E[3]-E[0],E[5]-E[2]),math.asin((E[4]-E[1])/20))]*8; w=.012
while time.time()-T<float(sys.argv[3]):
    J=[(c[rng.randint(len(c))][0]+w*rng.randn(),c[rng.randint(len(c))][1]+w*.8*rng.randn()) for _ in range(200)]
    A+=[(o['score'],y,p,o['same'],o['clr'][:3]) for (y,p),o in zip(J,prun([rot(b,y,p) for y,p in J],n=4))]; A.sort(key=lambda a:-a[0]); c=[a[1:3] for a in A[:12]]; w=max(w*.75,.0015)
print(len(A)); [print(a[0],'%.4f %.4f'%a[1:3],a[3:]) for a in A[:8]]; print(sum(a[0]>=5840 for a in A))
