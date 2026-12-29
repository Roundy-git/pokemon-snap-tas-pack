from ph import *
import time
AN={0x2da0:0,0x18f0:1,0x22e0:2,0x53e0:3,0x6930:4,0x3810:5}
F={}
import glob
for g in glob.glob('f1_*,*.p'): F.update(pickle.load(open(g,'rb')))
S=[s for s in pickle.load(open(sys.argv[1],'rb')) if s['k'] in (440,449,458,467) or 1][::4]; J=[]
for n in eval(sys.argv[2]):
    for s in S:
        t=[t for t in F[n] if t[0]==s['k']]
        if not t: continue
        t=t[0]; z=dict(s); z['P']=[(0x270,AN[t[1]],t[2],t[3],t[4],t[5],t[6]) if q[0]==0x270 else q for q in s['P']]
        for a in range(-5,3):
            for b in (-1,0,1): J.append((n,z,-3.07+.035*a,.13+.03*b))
O=prun([rec(z,y,p,0xba30) for n,z,y,p in J],n=3); R={}
for (n,z,y,p),o in zip(J,O):
    if o['score']>R.get((n,z['k']),(0,))[0]: R[n,z['k']]=(o['score'],round(y,3),round(p,3),o['same'],o['clr'][:5],o['tot'][:5])
for k in sorted(R): print(k,R[k])
