import pickle,sys
from qaim import *
import rd
sys.path[:0]=['/srv/bz/score']
from score import prun
ST={'kn13':('k6','aimq_kn13.p'),'kn1':('k6','aimq_kn1.p'),'kn5':('k6','aimq_kn5.p'),'i01':('i0','aimq_i01.p'),'i02':('i0','aimq_i02.p'),'j01':('j0','aimq_j01.p'),'j05':('j0','aimq_j05.p'),'h3a':('h3','aimq_h3a.p'),'h3b':('h3','aimq_h3b.p')}
X=[]
for t,(st,af) in ST.items():
    P=pickle.load(open('PH_%s.p'%t,'rb')); R=prun([p[0] for p in P],n=1); w=ldb(open('st/%s.wb'%st,'rb').read()); w.nrand=0; D=pickle.load(open(af,'rb')); H=[w]+runs(w,D['S']+[(0x2000,0,0)]*8); H={h.c.t:h for h in H}
    for p,r in zip(P,R):
        if p[2]%2 and r['score']>4000:
            # sim step whose visible counts fit best
            b=min(((sum(abs(a-c) for a,c in zip(sorted(list(q.clr)[:4]),sorted(r['clr'][:4]))),k) for k in range(p[3]-3,p[3]+1) if k in H for q in (sc(H[k]),)),default=None)
            if b: X.append((t,p[2],p[3],b,r,H[b[1]]))
for bx in(1,0):
    C.c_int.in_dll(rd.L,'FOCUS').value=bx; ok=0; o=[]; e=[]
    for t,wt,ps,b,r,h in X:
        q=sc(h); s=list(q.ctr)[:4]; ok+=sorted(s)==sorted(r['pic'][:4]); e.append(q.total-r['score']); 
        if bx and abs(q.total-r['score'])>20: print(t,wt,'photo step',ps,'fits sim',b[1],'diff',b[0],'real',r['score'],'sim',q.total,list(r['ctr'][:4]),s)
    print(bx,'centre equal',ok,'/',len(X),'score within 20:',sum(abs(v)<=20 for v in e),flush=True)
