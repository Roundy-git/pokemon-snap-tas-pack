from t33 import *
from collections import Counter
for src in (0,1,2,4,5,6):
    c=Counter(); an=Counter()
    for par,l in X[src]:
        for n,T,ey,lat,s,at in l:
            if T==7688 and len(s)==3:
                S=[int(np.linalg.norm(PT[k]-np.array(s[k][3]),axis=1).argmin()) for k in(1,2,3)]; f=lambda v:round((v+40)%80-40,1)
                q=tuple(f(s[k][1]-tmx(S[k-1])) for k in(1,2,3)); c[q[1:]]+=1; an[(s[2][0]//1632%2,q[1])]+=1; break
    print(src,'(at2,at3) offsets',c.most_common(8),'anim2',an.most_common(6))
def ev(a):
    key,S,x,y1,d2,d3=a; P,r,j=key; ex=PLN[P]; g12=ex[2][0]-ex[1][0]; D=ndraw(ex[2][2],ex[3][2]); aa=back(ex[2][2],4*r); sp2=spin(aa,ex[2][3][0]); sp3=spin(nth(aa,D-4*j),ex[3][3][0])
    ey=np.array([x,np.interp(x,RX,RY),np.interp(x,RX,RZ)]); e=ey-OFF6; Y=[np.arctan2(*(e-(PT[1][S[0]]-OFF6))[[0,2]])+y1,sp2[1]+sp2[0]*(S[1]+1),sp3[1]+sp3[0]*(S[2]+1)]; w=lambda t:round(t%80,3)
    (s,m),o=scene(e,S,[(0,tmx(S[0])),(0,w(tmx(S[1])+d2)),(0,w(tmx(S[2])+d3))],Y); g=np.random.default_rng(1); z=(0,1.4,.89)
    for i in range(220):
        y,p=np.array(z[1:])+g.normal(0,.02 if i<110 else .006,2); q=fast(s,e,at_of(e,y,p),m)
        if q.total>z[0]: z=(q.total,y,p)
    return a,z
J=[(key,S,x,y1,d2,d3) for key,S,xs in ((((43,91),161,1),(320,203,197),(11384,)),(((42,90),212,4),(321,203,198),(11402,)),(((43,91),161,1),(319,202,196),(11366,)),(((42,90),212,4),(320,202,197),(11384,))) for x in xs for y1 in(0,1.6) for d2 in(-1.6,-.8,0,.8,1.6) for d3 in(-.8,0,.8)]
t=time.time()
with mp.get_context('fork').Pool(4) as p: R=p.map(ev,J,1)
R.sort(key=lambda q:-q[1][0])
for a,z in R[:14]: print(z[0],a[0],a[1],a[3:],np.round(z[1:],3))
for d2 in(-1.6,-.8,0,.8,1.6): print(d2,[max(z[0] for a,z in R if a[4]==d2 and a[0]==k and a[1]==S) for k,S in dict.fromkeys((a[0],a[1]) for a,z in R)])
print(time.time()-t)
