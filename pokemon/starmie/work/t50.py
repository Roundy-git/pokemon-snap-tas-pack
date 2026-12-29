from t6 import *
import glob
AN=lambda p:p//1632%2
def rec(a):
    par,l=a; best=(0,); 
    for n,T,ey,lat,s,_a in l:
        if T%2 or not all(k in s for k in(1,2,3)) : continue
        S=[int(np.linalg.norm(PT[k]-np.array(s[k][3]),axis=1).argmin()) for k in(1,2,3)]; er=max(np.linalg.norm(PT[k][S[k-1]]-np.array(s[k][3])) for k in(1,2,3))
        if er>1 or S[2]<190 or abs(ey[0]-11385)>75: continue
        e=np.array(ey)-OFF6; an=[(AN(s[k][0]),float(round(min(s[k][1],80.),3))) for k in(1,2,3)]; (sc_,m),o=scene(e,S,an,[s[k][2] for k in(1,2,3)]); C=[angles(e,x) for x in centres(sc_)]
        dd=((C[1][0]-C[0][0]+np.pi)%(2*np.pi)-np.pi); z=(0,)
        for w in(.2,.4,.55):
            for v in(-.05,0,.05):
                y,p=C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v; q=fast(sc_,e,at_of(e,y,p),m).total
                if q>z[0]: z=(q,y,p)
        if z[0]>4800 and z[0]>=best[0]-60:
            g=np.random.default_rng(1)
            for _ in range(90):
                y,p=np.array(z[1:])+g.normal(0,.015,2); q=fast(sc_,e,at_of(e,y,p),m).total
                if q>z[0]: z=(q,y,p)
        if z[0]>best[0]: best=(z[0],n,T,S,[x[0] for x in an],ey,[round(float(q),3) for q in z[1:]],'cam',[round(float(q),3) for q in angles(e,np.array(_a)-OFF6)])
    return best,par
if __name__=='__main__':
    X=sum([pickle.load(open(f,'rb')) for f in glob.glob('t49_*.p')],[])
    with mp.get_context('fork').Pool(4) as p: R=p.map(rec,X,1)
    R.sort(key=lambda x:-x[0][0]); pickle.dump(R,open('t50.p','wb')); print(len(R))
    for b,par in R[:8]: print(b[0],b[1:4],round(b[5][0],1),b[6:9],par[0],len(par[1]))
