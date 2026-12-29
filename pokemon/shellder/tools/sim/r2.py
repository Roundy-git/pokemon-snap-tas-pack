# r2.py tag secs n cfg topn files.. : refine from diverse best lineups of files, pads old vectors, free-k start = real k
import sys; A_=sys.argv; sys.argv=['x']
exec(open('/tmp/sh/s/S.py').read().split("if __name__")[0])
import multiprocessing as mp; from score import prun
if __name__=='__main__':
    tag,secs,n,cfg,top=A_[1],float(A_[2]),int(A_[3]),eval(A_[4]),int(A_[5]); X=[]
    for f in A_[6:]: X+=[x for x in pickle.load(open(f,'rb')) if x[1]>0]
    X.sort(key=lambda a:-a[1]); T=[]; opt(*cfg); seen=[]
    for x in X:
        v=np.zeros(NV); v[:len(x[2])]=x[2]; w=v.copy(); C.setfree(0 if len(x[2])<24 or x[0][0]!=9 else 1); r=sc(v); C.setfree(FR)
        if len(x[2])<24:
            for i in range(4): v[19+i]=max(0,r['k'][i])
        key=(r['mi'],round(r['q']/.03),round(v[6]%6.283/.3))
        if seen.count(key)>=2: continue
        seen.append(key); T.append(v)
        if len(T)>=top: break
    J=[(cfg,2000+i+hash(tag)%9999,secs,T[i%len(T)]) for i in range(n)]
    with mp.Pool(4) as p: R=p.map(run,J,1)
    pickle.dump(R,open('R_%s.p'%tag,'wb')); print([round(r[1]) for r in R]); opt(*cfg)
    B=sorted(R,key=lambda a:-a[1])[:int(os.environ.get('SHOW','4'))]; Q=[sc(x[2]) for x in B]
    for x,r,g in zip(B,Q,prun([photo(x[2],r) for x,r in zip(B,Q)],n=1)): print(round(x[1]),'game',g['score'],g['same'],g['clr'][:5],'main',r['ids'][r['mi']],r['ids'],'parts',r['parts'].round().astype(int),'k',r['k'],'q %.3f l %.2f'%(r['q'],r['l']),'E',r['E'].round(),x[2].round(2).tolist())
