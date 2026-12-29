from real import *
import sys
sys.path.insert(0,'/srv/bz/score'); from score import prun
def f(a):
    n,o=a; r=o[0]; M=[x for x in mons_of(r) if x['id']==121]; v=view_of(r); eye,at=v[0],v[1]; s,m=compose(5,6,M,eye); z=fast(s,eye,at,m); q=best_aim(s,m,eye,seeds=[angles(eye,at)])
    S=[[k,int(np.linalg.norm(PT[k]-OFF6-np.array(x['pos']),axis=1).argmin())] for x in M if x['id']==121 for k in(1,2,3) if np.linalg.norm(PT[k]-OFF6-np.array(x['pos']),axis=1).min()<1]
    return n,z.total,[round(x,3) for x in angles(eye,at)],'best aim',[round(float(x),3) for x in q],S,[(x['id'],x['anim'],round(x['time'],1)) for x in M],np.round(eye+OFF6),o[4],o[5][0]
A=[]
for w in range(4):
    b,par,O=pickle.load(open('t25_%d.p'%w,'rb')); A+=[(w,O[0]),(w,O[1])]+[(w,o) for o in O[4:] if o[4]!=0][:3]
R=prun([a[1][0] for a in A],n=4)
with mp.get_context('fork').Pool(4) as p: Q=p.map(f,A,1)
for q,r in zip(Q,R): print('real',r['score'],r['clr'][:4],q)
