from t5 import *
EY=np.load('EY.npy'); E0=EY[np.linalg.norm(EY-np.array([11390,-7090,19609.]),axis=1)<95]; EM=np.array([11385,-7089,19609.])
def tm(k): n=(k+1); c=(n-1)//101; t=.8*(n-101*c); return float(round(min(t,79)/4)*4%80)   # animation time; one step lost per loop
def sc(c,n,seed,ey=None,ks=None,an=None,fine=0):
    """best photo for a spin set"""
    P,r,j,(g12,g23),sp,k0=c; g=np.random.default_rng(seed); best=(0,)
    E1=E0 if ey is None else ey
    for _ in range(n):
        k=int(k0+g.integers(-3,4)); S=[k+g23+g12,k+g23,k]; e=E1[g.integers(len(E1))]-OFF6; a=an or [int(x) for x in g.integers(0,2,3)]
        (s,m),o=scene(e,S,[(a[i],tm(S[i])) for i in range(3)],[sp[i][1]+sp[i][0]*(S[i]+1) for i in range(3)])
        C=[angles(e,x) for x in centres(s)]
        for w in(.2,.4,.55):
            for v in(-.05,0,.05):
                dd=((C[1][0]-C[0][0]+np.pi)%(2*np.pi)-np.pi); y,p=C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v
                q=fast(s,e,at_of(e,y,p),m).total
                if q>best[0]: best=(q,S,tuple(e+OFF6),(y,p),a)
    if fine and best[0]>4500:
        _,S,e,ap,a=best; e=np.array(e)-OFF6; (s,m),o=scene(e,S,[(a[i],tm(S[i])) for i in range(3)],[sp[i][1]+sp[i][0]*(S[i]+1) for i in range(3)]); z=best_aim(s,m,e,seeds=[ap])
        if z[0]>best[0]: best=(z[0],S,tuple(e+OFF6),z[1:],a)
    return best
def cands():
    o=[]; w=lambda x:(x+np.pi)%(2*np.pi)-np.pi
    for P,ex in B.items():
        if P==61: continue
        gp=(ex[2][0]-ex[1][0],ex[3][0]-ex[2][0]); s2=ex[2][1]; q2=ex[2][3][0][0]; D=ndraw(s2,ex[3][1]); 
        # seeds before: walk backward
        for r in range(0,230):
            a=back(s2,4*r); sp2=spin(a,q2)
            for j in range(0,gp[1]):
                sp3=spin(nth(a,D-4*j),0)
                for g23 in (gp[1],gp[1]-1) :
                  for g12 in (gp[0]+gp[1]-g23,):
                    for k in range(188,205,2):
                        d3=w(sp3[1]+sp3[0]*(k+1)-np.arctan2(*(EM-PT[3][k])[[0,2]])); d2=w(sp2[1]+sp2[0]*(k+g23+1)-np.arctan2(*(EM-PT[2][k+g23])[[0,2]]))
                        if -.5<d3<-.1 and -.1<d2<.6 and g23==gp[1]: o.append(((d3+.3)**2+(d2-.25)**2/2,(P,r,j,(g12,g23),(spin(ex[1][1],0),sp2,sp3),k)))
    o.sort(key=lambda x:x[0]); seen={}; 
    for x in o: seen.setdefault(x[1][:3],x[1])
    return list(seen.values())
IN=pow(0x343FD,-1,1<<32)
def back(s,n):
    for _ in range(n): s=((s-0x269EC3)*IN)&0xffffffff
    return s
def g1(a): return sc(a[0],a[1],a[2],fine=a[3]),a[0]
if __name__=='__main__':
    C_=cands(); print('candidates',len(C_),flush=True); t=time.time()
    with mp.get_context('fork').Pool(4) as p:
        R=[]; 
        for x in p.imap_unordered(g1,[(c,10,1,0) for c in C_[:4000]],8):
            R.append(x)
            if time.time()-t>50: break
        R.sort(key=lambda x:-x[0][0]); print(len(R),[x[0][0] for x in R[:10]],time.time()-t,flush=True)
        p.terminate()
    with mp.get_context('fork').Pool(4) as p:
        Q=p.map(g1,[(x[1],70,s,1) for x in R[:60] for s in (2,)],1); Q.sort(key=lambda x:-x[0][0])
    pickle.dump((R,Q),open('t6.p','wb'))
    for x in Q[:15]: print(x[0][0],x[0][1],np.round(x[0][2]),x[0][4],'P r j',x[1][:3],x[1][3])
    print(time.time()-t)
