# sv3.py OUT TAGPREFIX N files... : save top N distinct climbed throws (c3_*) as states with shared-sim rating
import sys; sys.path[:0]=['/srv/sim/c']; A=sys.argv[1:]; sys.argv=['x','1']
from chk import *
from lp import L as LP
pre,N,files=A[0],int(A[1]),A[2:]; C=[]
def rt(a):
    b,T0,o=a; q=np.frombuffer(b,cr.SM).copy(); R=[]; AN.run(vp(q),max(1,T0-4-int(q[0]['T'])))
    while int(q[0]['T'])<=T0+5:
        M=mons(q[0]); E=eyeS(q); e=E+[7000,0,-1000]
        if max(m[4]==8 for m in M):
            m=mons_(M); m.sort(key=lambda z:-(z['anim']==8)); s,me=lib.compose(2,4,m,e); v=search.best_aim(s,me,e,seeds=[(o[1],o[2])]); R.append((v[0],int(q[0]['T']),v[1],v[2]))
        AN.run(vp(q),1)
    return sorted(R,key=lambda r:-r[0])
J=[]
for f in files:
    k=f.split('_')[1][1:]; src={'a':'Fa_7','b':'Fb_7','c':'Fc_7'}.get(k,k); seen=[]
    for c in pickle.load(open(f,'rb')):
        if any(abs(c[0]-s)<2 for s in seen) or not c[6]: continue
        seen.append(c[0]); J.append((src,c))
        if len(seen)>7: break
with mp.get_context('fork').Pool(4) as pool: X=pool.map(rt,[(c[6][4],c[6][0],c[6][1]) for _,c in J],chunksize=1)
C=[(x[0][0],s_,c,x) for x,(s_,c) in zip(X,J) if x]
C.sort(key=lambda c:-c[0]); P=LP('sv'+pre,'/srv/bz/w/%s.State'%C[0][1],80)
for n,(v,src,c,R) in enumerate(C[:N]):
    P.e.load('/srv/bz/w/%s.State'%src); i0=len(pickle.load(open(src+'.p','rb'))[0])
    for x in c[3][i0:]: P.e.step(*x)
    P.e.save('/srv/bz/w/%s%d_8.State'%(pre,n)); pickle.dump((c[3],c[4],[],v,c[2],R),open('%s%d_8.p'%(pre,n),'wb')); print('%s%d_8'%(pre,n),src,'crowd',round(c[0]),'shared',[(r[0],r[1],round(r[2],3),round(r[3],3)) for r in R[:4]],flush=True)
P.e.close()
