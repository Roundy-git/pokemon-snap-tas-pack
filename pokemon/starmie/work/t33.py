from t31 import *
from t12 import BB
from t5 import spin
from B import ndraw,nth
from t6 import back
def tmx(k): c=k//101; return round(min(.8*(k+1-101*c),80.),3)
PLN={}
for P,(ex,_) in BB.items():
    if len(ex)==3: PLN[P]={k:(ex[k][4]-68-P[0],ex[k][0],ex[k][1],ex[k][2]) for k in ex}
for w in range(4):
    for P,ex in pickle.load(open('t32_%d.p'%w,'rb')).items():
        if len(ex)==3:
            d={}
            for k,(j,T,sd,yw) in ex.items(): d[k]=(j,T,sd,[q for q in range(8) if min(abs(wr(spin(sd,q)[1]+m*spin(sd,q)[0]-yw)) for m in(0,1))<.002])
            PLN[P]=d
def fine(S,yw,x,n1=12,seed=0,start=None):
    ey=np.array([x,np.interp(x,RX,RY),np.interp(x,RX,RZ)]); e=ey-OFF6; (s,m),o=scene(e,S,[(0,tmx(S[i])) for i in range(3)],yw); g=np.random.default_rng(seed)
    if start: Z=[(0,*start)]
    else:
        C=[angles(e,q) for q in centres(s)]; dd=wr(C[1][0]-C[0][0]); Z=[]
        for w in(.25,.5):
            for v in(-.04,-.01,.02): y,p=C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v; Z.append((fast(s,e,at_of(e,y,p),m).total,y,p))
    z=max(Z)
    for i in range(n1):
        y,p=np.array(z[1:])+g.normal(0,.014 if i<n1/2 else .006,2); q=fast(s,e,at_of(e,y,p),m).total
        if q>z[0]: z=(q,y,p)
    return z
XK={194:11350,195:11360,196:11370,197:11385,198:11402,199:11410,200:11420}
def st1(c): P,r,j,k,S,yw=c; return max((*fine(S,yw,XK[k]+d),XK[k]+d) for d in(-8,8)),c
def st2(a):
    z,c=a; P,r,j,k,S,yw=c; b=z
    for x in range(z[3]-24,z[3]+30,6): b=max(b,(*fine(S,yw,x,70),x))
    return b,c
if __name__=='__main__':
    C_=[]; bad=0
    for P,ex in PLN.items():
        if ex[3][1]-ex[2][1]>13 or not(ex[2][3] and ex[3][3]): bad+=1; continue
        g12,g23=ex[2][0]-ex[1][0],ex[3][0]-ex[2][0]; D=ndraw(ex[2][2],ex[3][2])
        for r in range(135,266):
            a=back(ex[2][2],4*r); sp2=spin(a,ex[2][3][0]); s1=back(ex[1][2],4*max(0,r-g12)); sp1=spin(s1,(ex[1][3] or [0])[0])
            for j in range(0,min(g23,D//4)+1):
                sp3=spin(nth(a,D-4*j),ex[3][3][0])
                for k in XK:
                    S=(k+g23+g12,k+g23,k); yw=[sp[1]+sp[0]*(s+1) for sp,s in zip((sp1,sp2,sp3),S)]; E=np.array([XK[k],-7090.8,19609.4])
                    d=[wr(yw[i]-np.arctan2(*(E-PT[i+1][S[i]])[[0,2]])) for i in(1,2)]
                    if -.45<d[1]<.08 and -.05<d[0]<.6: C_.append((((d[1]+.12)/.25)**2+((d[0]-.25)/.3)**2,(P,r,j,k,S,yw)))
    C_.sort(key=lambda q:q[0]); print('plans',len(PLN)-bad,'candidates',len(C_),flush=True); t=time.time(); R=[]
    with mp.get_context('fork').Pool(4) as p:
        for z in p.imap_unordered(st1,[c for _,c in C_],8):
            R.append(z)
            if time.time()-t>55: break
        p.terminate()
    R.sort(key=lambda z:-z[0][0]); print(len(R),[z[0][0] for z in R[:8]],flush=True); Q=[]
    with mp.get_context('fork').Pool(4) as p:
        for z in p.imap_unordered(st2,R[:150],1):
            Q.append(z)
            if time.time()-t>98: break
        p.terminate()
    Q.sort(key=lambda z:-z[0][0]); pickle.dump(Q,open('t33.p','wb')); print(len(Q))
    for z,c in Q[:16]: print(z[0],np.round(z[1:],3),c[:5],'T3',PLN[c[0]][3][1])
