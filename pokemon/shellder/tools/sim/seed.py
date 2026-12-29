# build start vectors: lineup views of R_fk2 with rides from fit
import sys;sys.argv=['x'];exec(open('S.py').read().split("if __name")[0])
X=sorted(pickle.load(open('R_fk2.p','rb')),key=lambda a:-a[1])
rides=[[.33,.73,5.0,58.26,-.47,137.86,-2.62,0,145.29],[.78,3.02,-1.59,161.97,-3.58,64.4,-.58,0,145]]
w=lambda a:(a+pi)%(2*pi)-pi; out=[]; opt(0,15,0)
for x in X[:3]:
    for r in rides:
        v=x[2].copy(); v[0]=r[0];v[11]=w(r[1]);v[1]=w(r[2]);v[3]=r[3];v[2]=w(r[4]);v[17]=r[5];v[18]=w(r[6]);v[4]=0;v[16]=0
        b=None
        for N in range(140,280):
            v[5]=N+.5; q=sc(v)
            if q['s']>-1 and (b is None or abs(q['k'][0]-146)<b[0]): b=(abs(q['k'][0]-146),N,q['s'],q['k'],q['q'],q['l'])
        v[5]=b[1]+.5; print(b); out.append(((0,15,150),b[2]+5000,v))
pickle.dump(out,open('R_seed.p','wb'))
