# an.py tag secs cfg topn file : for each of the best lineups, try every animation phase (step 3)
import sys;B_=sys.argv; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
if __name__=='__main__':
    tag,secs,cfg,top=B_[1],float(B_[2]),eval(B_[3]),int(B_[4]); T=[]
    for f in B_[5:]: T+=pickle.load(open(f,'rb'))
    T=div(T,top); J=[]
    for x in T:
        for a in range(0,79,int(os.environ.get('ST','3'))): v=x[2].copy(); v[9]=a+.5; J.append((cfg,77+a,secs,(x[3],v),float(os.environ.get('T0','60'))))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    pickle.dump(R,open('R_%s.p'%tag,'wb')); opt(*cfg); print(sorted([(round(r[1]),int(r[2][9])) for r in R])[::-1][:14]); show(sorted(R,key=lambda a:-a[1])[:2]+div(R,int(os.environ.get('SHOW','5'))))
