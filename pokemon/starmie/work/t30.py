from t6 import *
import glob
X={}
for f in glob.glob('t23_*.p'):
    for par,l in pickle.load(open(f,'rb')): X.setdefault(par[0],[]).append((par,l))
wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi
def job(a):
    src,T,an,(S,at,yw),EYS=a; best=(0,)
    for ey in EYS:
        e=ey-OFF6; (s,m),o=scene(e,S,[(an[i],at[i]) for i in range(3)],yw); C=[angles(e,x) for x in centres(s)]; z=(0,)
        dd=wr(C[1][0]-C[0][0])
        for w in(.2,.4,.55):
            for v in(-.04,0,.04):
                y,p=C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v; q=fast(s,e,at_of(e,y,p),m).total
                if q>z[0]: z=(q,y,p)
        g=np.random.default_rng(0)
        for _ in range(45):
            y,p=np.array(z[1:])+g.normal(0,.014,2); q=fast(s,e,at_of(e,y,p),m).total
            if q>z[0]: z=(q,y,p)
        if z[0]>best[0]: best=(z[0],round(float(ey[0])),[round(float(q),3) for q in z[1:]])
    return best,src,T,an,S
if __name__=='__main__':
    J=[]
    for src in sorted(X):
        E_={}; st={}
        for par,l in X[src]:
            for n,T,ey,lat,s,at in l:
                if T%2==0 and len([k for k in(1,2,3) if k in s])==3:
                    S=tuple(int(np.linalg.norm(PT[k]-np.array(s[k][3]),axis=1).argmin()) for k in(1,2,3))
                    if 11340<ey[0]<11440: E_[round(ey[0]/12)]=np.array(ey)
                    if T in(7686,7688,7690): st.setdefault((T,S),[]).append(([round(min(s[k][1],80.),3) for k in(1,2,3)],[s[k][2] for k in(1,2,3)]))
        print(src,len(X[src]),'x',[round(l[15][2][0]) for p,l in X[src]][:12],len(E_),sorted({k:len(v) for k,v in st.items()}.items(),key=lambda q:-q[1])[:4])
        for (T,S),v in sorted(st.items(),key=lambda q:-len(q[1]))[:3]:
            for a in range(8): J.append((src,T,[a&1,a>>1&1,a>>2],(S,*v[0]),[E_[k] for k in sorted(E_)] or [np.array([x,-7090.8,19609.5]) for x in range(11345,11440,12)]))
    t=time.time(); R=[]
    with mp.get_context('fork').Pool(4) as p:
        for z in p.imap_unordered(job,J,1):
            R.append(z)
            if time.time()-t>80: break
        p.terminate()
    R.sort(key=lambda z:-z[0][0]); print(len(R),len(J))
    for z in R[:16]: print(z)
