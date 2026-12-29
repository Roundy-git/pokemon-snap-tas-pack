from t33 import *
for src,key in((4,((43,91),161,1)),(0,((42,90),212,4)),(6,((42,91),162,0))):
    P,r,j=key; ex=PLN[P]; g12=ex[2][0]-ex[1][0]; D=ndraw(ex[2][2],ex[3][2]); a=back(ex[2][2],4*r); sp2=spin(a,ex[2][3][0]); sp3=spin(nth(a,D-4*j),ex[3][3][0]); sp1=spin(back(ex[1][2],4*max(0,r-g12)),(ex[1][3] or [0])[0])
    print(key,'rates',[round(float(s[0]),4) for s in(sp1,sp2,sp3)]); 
    for par,l in X[src][:3]:
        for n,T,ey,lat,s,at in l:
            if T in(7686,7688) and len(s)==3:
                S=[int(np.linalg.norm(PT[k]-np.array(s[k][3]),axis=1).argmin()) for k in(1,2,3)]; er=[round(float(np.linalg.norm(PT[k][S[k-1]]-np.array(s[k][3]))),1) for k in(1,2,3)]
                print(par,n,T,S,er,'yaw err',[round(float(wr(s[k][2]-sp[1]-sp[0]*(S[k-1]+1))),3) for k,sp in zip((1,2,3),(sp1,sp2,sp3))],'at',[round(s[k][1]-tmx(S[k-1]),2) for k in(1,2,3)])
