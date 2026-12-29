import sys; A_=sys.argv; sys.argv=['x']
exec(open('/tmp/sh/s/S.py').read().split("if __name__")[0])
import multiprocessing as mp; from score import prun
# ref.py tag secs n files.. : cfg given, half random restarts, half refine best
if __name__=='__main__':
    tag,secs,n,cfg=A_[1],float(A_[2]),int(A_[3]),eval(A_[4]); X=[]
    for f in A_[5:]: X+=[x for x in pickle.load(open(f,'rb')) if x[0][1]==cfg[1] and x[0][0]<=cfg[0]]
    X.sort(key=lambda a:-a[1]); T=[x[2] for x in X[:max(1,n//3)]]
    J=[(cfg,1000+i+hash(tag)%9999,secs,T[(i//2)%len(T)] if i%2 and T else None) for i in range(n)]
    with mp.Pool(4) as p: R=p.map(run,J,1)
    pickle.dump(R,open('R_%s.p'%tag,'wb')); print([(round(r[1]),'r' if j[3] is not None else 'n') for r,j in zip(R,J)]); opt(*cfg)
    B=sorted(R,key=lambda a:-a[1])[:5]; Q=[sc(x[2]) for x in B]
    for x,r,g in zip(B,Q,prun([photo(x[2],r) for x,r in zip(B,Q)],n=1)): print(round(x[1]),'game',g['score'],g['same'],g['clr'][:5],'main',r['ids'][r['mi']],r['ids'],'parts',r['parts'].round().astype(int),'k',r['k'],'q %.3f l %.2f'%(r['q'],r['l']),'E',r['E'].round(),x[2].round(2).tolist())
