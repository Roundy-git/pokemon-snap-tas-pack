import sys; sys.path.insert(0,'/tmp/w')
from sc import *
f,la,FS,seed,n=sys.argv[1],eval(sys.argv[2]),eval(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
P=[r for r in pickle.load(open('/tmp/w/%s.p'%f,'rb')) if r[1] in FS and r[0]==la]; rng=np.random.default_rng(seed)
AR=eval(sys.argv[6]) if len(sys.argv)>6 else (.016,.042); BR=eval(sys.argv[7]) if len(sys.argv)>7 else (-.08,.05)
J=[(r,rng.uniform(*AR),rng.uniform(*BR)) for i in range(n//len(P)) for r in P]; q=prun([aim(r[2],a,b) for r,a,b in J]); O=[]
for (r,a,b),s in zip(J,q): k=0 if s['clr'][0]>s['clr'][1] else 1; O.append((s['score'],s['same'],r[1],round(a,4),round(b,4),s['clr'][:3],s['tot'][:3]))
O.sort(key=lambda z:-z[0]); print(la,len(O),*O[:9],sep='\n '); pickle.dump(O,open('/tmp/w/sc5_%d.p'%seed,'wb'))
