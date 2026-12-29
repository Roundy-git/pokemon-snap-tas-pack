from t33 import *
P,r,j=((43,91),161,1); ex=PLN[P]; g12=ex[2][0]-ex[1][0]; D=ndraw(ex[2][2],ex[3][2]); a=back(ex[2][2],4*r); sp2=spin(a,ex[2][3][0]); sp3=spin(nth(a,D-4*j),ex[3][3][0]); sp1=spin(back(ex[1][2],4*max(0,r-g12)),(ex[1][3] or [0])[0])
S=(320,203,197); yw=[sp[1]+sp[0]*(s+1) for sp,s in zip((sp1,sp2,sp3),S)]
def ev(a):
    d1,at1,at2,an=a; x=11387; b=(0,)
    ey=np.array([x,np.interp(x,RX,RY),np.interp(x,RX,RZ)]); e=ey-OFF6; Y=[yw[0]+d1,yw[1],yw[2]]; (s,m),o=scene(e,S,[(an,tmx(S[0])+at1),(an,tmx(S[1])+at2),(an,tmx(S[2]))],Y); g=np.random.default_rng(1); z=(0,1.386,.892)
    for i in range(500):
        y,p=np.array(z[1:])+g.normal(0,.02 if i<250 else .006,2); q=fast(s,e,at_of(e,y,p),m)
        if q.total>z[0]: z=(q.total,y,p)
    return a,z
J=[(d,a1,a2,an) for d in(0,2.24) for a1,a2 in((0,0),(1.6,1.6),(0,1.6),(1.6,0)) for an in(0,1)]+[(d,0,0,0) for d in np.arange(.4,6.2,.4)]
with mp.get_context('fork').Pool(4) as p:
    for a,z in p.map(ev,J,1): print([round(float(v),2) for v in a],z[0],np.round(z[1:],3))
