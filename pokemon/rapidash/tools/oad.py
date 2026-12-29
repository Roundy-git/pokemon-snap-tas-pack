from oa import *
R=pickle.load(open(sys.argv[1],'rb')); 
for i in eval(sys.argv[2]):
    J=[(-3.115+.0025*a,.108+.002*b) for a in range(28) for b in range(15)]; O=prun([rot(R[i],y,p) for y,p in J],n=3); Z=sorted(zip([o['score'] for o in O],J,[(o['same'],o['clr'][:5]) for o in O]),reverse=True,key=lambda z:z[0]); print(sys.argv[1],i,[(z[0],round(z[1][0],4),round(z[1][1],4)) for z in Z[:7]],Z[0][2],flush=True)
