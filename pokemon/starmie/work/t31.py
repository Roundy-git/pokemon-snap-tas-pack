from t30 import *
def job2(a):
    src,T,(S,at,yw),x=a; ey=np.array([x,np.interp(x,RX,RY),np.interp(x,RX,RZ)]); e=ey-OFF6; (s,m),o=scene(e,S,[(0,at[i]) for i in range(3)],yw); C=[angles(e,q) for q in centres(s)]
    dd=wr(C[1][0]-C[0][0]); Z=[]
    for w in(.2,.4,.55):
        for v in(-.05,-.02,.01,.04):
            y,p=C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v; Z.append((fast(s,e,at_of(e,y,p),m).total,y,p))
    Z.sort(reverse=True); z=Z[0]; g=np.random.default_rng(0)
    for c in Z[:2]:
        for i in range(90):
            y,p=np.array(c[1:])+g.normal(0,.015 if i<45 else .006,2); q=fast(s,e,at_of(e,y,p),m).total
            if q>c[0]: c=(q,y,p)
        z=max(z,c)
    return z[0],src,T,S,x,[round(float(q),3) for q in z[1:]]
PTS=sorted([tuple(l_[2]) for v in X.values() for p,l in v for l_ in l if 11250<l_[2][0]<11520 and l_[1]%2==0]); RX=np.array([p[0] for p in PTS]); RY=np.array([p[1] for p in PTS]); RZ=np.array([p[2] for p in PTS])
if __name__=='__main__':
    J=[]
    for src in sorted(X):
        st={}
        for par,l in X[src]:
            for n,T,ey,lat,s,at in l:
                if T%2==0 and len([k for k in(1,2,3) if k in s])==3:
                    S=tuple(int(np.linalg.norm(PT[k]-np.array(s[k][3]),axis=1).argmin()) for k in(1,2,3)); st.setdefault((T,S),[]).append(([round(min(s[k][1],80.),3) for k in(1,2,3)],[s[k][2] for k in(1,2,3)]))
        top=[]
        for T in(7684,7686,7688,7690,7692):
            c=[(len(v),S,v) for (t,S),v in st.items() if t==T]
            if c: n,S,v=max(c,key=lambda q:q[0]); top.append((T,S,v[0]))
        for T,S,v in top:
            for x in range(11330,11446,6): J.append((src,T,(S,*v),float(x)))
    import random; random.Random(1).shuffle(J); t=time.time(); R=[]
    with mp.get_context('fork').Pool(4) as p:
        for z in p.imap_unordered(job2,J,4):
            R.append(z)
            if time.time()-t>95: break
        p.terminate()
    print(len(R),len(J)); R.sort(key=lambda z:-z[0]); pickle.dump(R,open('t31.p','wb'))
    b={}
    for z in R: b.setdefault((z[1],z[2]),[]).append(z)
    for k,v in sorted(b.items(),key=lambda q:-q[1][0][0])[:14]: print(k,v[0][3],[(z[0],z[4],z[5]) for z in v[:4]])
