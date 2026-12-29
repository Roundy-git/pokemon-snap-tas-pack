from t47 import *
import itertools
def job(a):
    d1,dx2,dx3,sw,x=a; S=(320,203,197); base=BASE; e=np.array([x,np.interp(x,RX,RY),np.interp(x,RX,RZ)]); f1=float(np.arctan2(*(e-PT[1][S[0]])[[0,2]])); yw=[f1+d1,base[1]+dx2,base[2]+dx3]; ee=e-OFF6
    (s,m),o=scene(ee,S,[(0,tmx(S[0])),(0,round((tmx(S[1])+sw)%80,3)),(0,tmx(S[2]))],yw); g=np.random.default_rng(3); z=(0,)
    for st in((1.411,.882),(1.39,.89)):
        c=(fast(s,ee,at_of(ee,*st),m).total,*st)
        for i in range(110):
            y,p=np.array(c[1:])+g.normal(0,.016 if i<55 else .005,2); q=fast(s,ee,at_of(ee,y,p),m).total
            if q>c[0]: c=(q,y,p)
        z=max(z,c)
    return z,a
from t43 import yw0
BASE=yw0((320,203,197))
if __name__=='__main__':
    e=np.array([11384,-7090.8,19609.5]); print('ride facing S2,S3',[round(float(wr(BASE[i]-np.arctan2(*(e-PT[i+1][(320,203,197)[i]])[[0,2]]))),2) for i in(1,2)])
    J=[(d1,0,0,sw,x) for d1 in(-.14,2.62,2.89,-2.46,-2.74) for sw in(-1.6,-.8,0,.8) for x in range(11366,11400,6)]
    J+=[(2.89,np.radians(6*u),np.radians(6*v),sw,x) for u,v in((1,0),(2,0),(3,0),(1,-1),(2,-1),(0,-1)) for sw in(-.8,0) for x in(11372,11384)]
    with mp.get_context('fork').Pool(4) as p: R=p.map(job,J,2)
    b={}
    for z,a in R: k=(a[0],round(float(np.degrees(a[1]))),round(float(np.degrees(a[2]))),a[3]); b[k]=max(b.get(k,(0,)),(z[0],a[4],[round(float(q),3) for q in z[1:]]))
    for k,v in sorted(b.items(),key=lambda q:-q[1][0])[:24]: print(v,'S1 facing',k[0],'extra turn',k[1:3],'swim',k[3])
