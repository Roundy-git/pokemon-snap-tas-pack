from pl import *; from path import PA; import time
sz=lambda c:(int((.2+.8*(min(c,768)-4)/764)*100+.5))*10 if c>=4 else 0
def bon(r,i):
    c,t=r['clr'][i],r['tot'][i]; return int((min(1,c/t)*sz(c)+5)/10)*10 if t>0 else 0
t0=time.time()
if sys.argv[1]=='main':
    P=[];Q=[]
    for m in (3.835,3.841,3.847,3.853):
        yw,pt=aimat(m,A+[0,55,0])
        for t in (59.5,60.5,61.5,62.5):
            for ox in (-.2,-.17,-.14,-.1,.1,.14,.17,.2):
                for oy in (-.16,-.1,0,.1,.16): P.append(rec(m,yw+ox,pt+oy,[(2,t,A,YA,5)])); Q.append((m,t,ox,oy))
    R=prun(P,n=2); print(len(P),[x for x in sorted(((r['score'],r['clr'][0]),q) for r,q in zip(R,Q))[::-1][:5]])
else:
    P=[];Q=[]; L=[('stump',B,YB,a,t) for a,t in ((2,60),(2,27),(6,18),(5,19),(8,13))]+[('path%d'%k,np.array(v[1:4]),v[4],a,t) for k in PA for v in PA[k][::2] if v[0]>.6 for a,t in ((4,5),(5,14))]
    for n,s,y,a,t in L:
        for m in (3.79,3.82,3.85):
            yw,pt=aimat(m,s+[0,55,0])
            for ox in (-.2,.2,-.27,.27):
                for oy in (0,.12,-.12): P.append(rec(m,yw+ox,pt+oy,[(a,t,s,y,0)])); Q.append((n,s.round().tolist(),a,m,ox,oy))
    R=prun(P,n=2); print(len(P),sorted(((bon(r,0),r['clr'][0]),q) for r,q in zip(R,Q))[::-1][:5])
print(time.time()-t0)
