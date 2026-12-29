from lo import *
import sys
rng=np.random.default_rng(5); k=int(sys.argv[1])
J=[('/srv/bz/w/jynx.photo',-3.0756,-.49625)]
Q=[];T=[]
r=open(J[0][0],'rb').read()
for s in (.002,.005):
    for _ in range(110): 
        q=np.array(J[0][1:])+rng.normal(size=2)*s; T.append(s); Q.append(reaim(r,*q))
R=prun(Q,n=1); 
for s in (.002,.005):
    v=np.array([z['score'] for t,z in zip(T,R) if t==s]); print(k,s,'max',v.max(),'median',np.median(v),{c:round(float((v>=c).mean()),3) for c in(4400,4430,4450,4460,4470)})
# other cart spots/moments, same aim +- .002
E=[]
for c in range(7219,7234):
    for kA in(192,194,196):
        f='L_%d_6870_6590_160_%d.ph'%(c,kA)
        if os.path.exists(f): r=open(f,'rb').read(); E+= [(c,kA,reaim(r,*(np.array(J[0][1:])+rng.normal(size=2)*.002))) for _ in range(8)]
R=prun([e[2] for e in E],n=1); D={}
for e,z in zip(E,R): D.setdefault(e[0],[]).append(z['score'])
for c in D: print(k,c,sorted(D[c])[::-1][:12],np.median(D[c]))
