from final2b import *
import sys, final2b
final2b.PLIM=9
for o,s,f,k in (('f3','P3z1','J_P3z1_300.p',0),('e1','P3z1','H_P3z1_100.p',0)):
    D=pickle.load(open('D_%s.p'%s,'rb')); x=pickle.load(open(f,'rb'))[k] if o!='f3' else None
    X=pickle.load(open('X_%s.p'%o,'rb')); 
    pl=x or (0,5,.081370,0,382,((30,73),(105,152),(223,273)),207); sp=getspot(5,.0814,0); r=plan(D,pl[4],pl[5],sp,5,pl[6],extra1=11 if x is None else 5); print(o,r[3])
    for a,q in zip(r[1],sorted(X['rec']['P'],key=lambda q:q['beh'])): print([round(v,1) for v in a[:3]],round(a[5],1),round(a[3]%6.283,2),'real',[round(q[j],1) for j in 'xyz'],round(q['at'],1),round(q['yaw']%6.283,2))
