from p5 import *
from f2n import F2N
c=C3('tpm',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.load(pickle.load(open('n2.p','rb'))); c.mk[2]=1; W=c.gw(2); c.mk[2]=0; G=c.gw(2)
r=np.load('r10.npz'); g=np.load('g10.npz'); m=r['G'][1]; xs,zs=g['xs'],g['zs']; t=time.time(); O=[]
for z in range(1210,1500,15):
    for x in range(730,1000,15):
        if not m[int(round((z-zs[0])/10)),int(round((x-xs[0])/10))]: continue
        for k in range(18):
            y=k*2*math.pi/18; f=F2N(x,z,y)
            if f<-22: continue
            n=[int(W.walk((float(x),float(z),y),ch)[0]) for ch in range(3)]; O.append((sum(a<12 for a in n),round(f),x,z,round(y,2),n))
O.sort(key=lambda o:(-o[0],-o[1])); import collections; print(len(O),collections.Counter(o[0] for o in O)); [print(o) for o in O[:25]]; pickle.dump(O,open('trapmap.p','wb'))
c.e.close(); print(time.time()-t)
