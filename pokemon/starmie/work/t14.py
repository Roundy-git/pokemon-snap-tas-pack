from t13 import *
def pol(a):
    c,ini,seed,secs=a; P,r,j,(g12,g23),sp,k0=c; g=np.random.default_rng(seed); t0=time.time(); best=cur=(ini[0],ini[1][2],np.array(ini[2]),tuple(ini[3]),list(ini[4]))
    while time.time()-t0<secs:
        _,k,ey,ap,an=cur; an=list(an); k=int(np.clip(k+g.integers(-2,3),186,206)); ey=E1[np.linalg.norm(E1-ey,axis=1)<g.choice([25,60,120])]; ey=ey[g.integers(len(ey))]
        if g.random()<.25: i=g.integers(3); an[i]=1-an[i]
        S=[k+g23+g12,k+g23,k]; e=ey-OFF6; (s,m),o=scene(e,S,[(an[i],tm(S[i])) for i in range(3)],[sp[i][1]+sp[i][0]*(S[i]+1) for i in range(3)])
        C=[angles(e,x) for x in centres(s)]; dd=((C[1][0]-C[0][0]+np.pi)%(2*np.pi)-np.pi); A=[(C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v) for w in(.3,.5) for v in(-.04,.04)]+[(ap[0]+x,ap[1]+y) for x,y in g.normal(0,.03,(5,2))]
        q=max(((fast(s,e,at_of(e,*a_),m).total,a_) for a_ in A),key=lambda z:z[0])
        for _ in range(5):
            a_=tuple(np.array(q[1])+g.normal(0,.012,2)); z=fast(s,e,at_of(e,*a_),m).total
            if z>=q[0]: q=(z,a_)
        n=(q[0],k,ey,q[1],an)
        if n[0]>=cur[0] or g.random()<np.exp((n[0]-cur[0])/12): cur=n
        if n[0]>best[0]: best=n
    return best,c
if __name__=='__main__':
    C_=[c for c in cands(300) if c[1]>=150]; print('new',len(C_),flush=True); t=time.time(); R=[]; Q=pickle.load(open('t13.p','rb'))[1]
    with mp.get_context('fork').Pool(4) as p:
        for x in p.imap_unordered(g2,[(c,12,1,0) for c in C_],4):
            R.append(x)
            if time.time()-t>42: break
        p.terminate()
    R.sort(key=lambda x:-x[0][0]); print(len(R),[x[0][0] for x in R[:6]],flush=True)
    top=Q[:14]+R[:22]
    with mp.get_context('fork').Pool(4) as p: Z=p.map(pol,[(c,x,3,6.5) for x,c in top],1)
    Z.sort(key=lambda z:-z[0][0]); pickle.dump(Z,open('t14.p','wb'))
    for b,c in Z[:14]: print(b[0],'k',b[1],b[2].round(),np.round(b[3],3),b[4],c[:4])
