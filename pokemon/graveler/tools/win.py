# fast scorer: best aim per (key, mt) ; and hit chance with aim noise
import sys,json; K=int(sys.argv[1]); 
import conf; from conf import *
random.seed(K); p0=None
R=pickle.load(open(glob.glob('/tmp/w/cma_K%d_*.p'%{41:41,42:42,43:43,40:40}[K])[0],'rb')); b=R[0][2]
for mt in [b[0]+d for d in(-.02,-.015,-.01,-.005,-.0025,0,.0025,.005,.01,.015,.02)]:
    best=None
    for r in R[:4]:
        q=list(r[2]); q[0]=mt; v=f(q)
        for s in(.02,.006,.002):
            for _ in range(120):
                z=list(v[2]); z[4]+=random.gauss(0,s); z[5]+=random.gauss(0,s); z[2]=min(109,max(91,z[2]+random.gauss(0,s*100))); w=f(z); v=max(v,w,key=lambda x:x[0])
        if best is None or v[0]>best[0]: best=v
    out=[]
    for sg in(.002,.004):
        S=[]
        for _ in range(250):
            z=list(best[2]); z[4]+=random.gauss(0,sg); z[5]+=random.gauss(0,sg); S.append(f(z)[1])
        out.append([round(sum(s>=T for s in S)/250,2) for T in(5930,5950,5960,5970,5980)])
    print(KEYS[K][1],round(mt,4),best[1],round(best[0]),round(best[2][2],1),out)
