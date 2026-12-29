from ann import *
import sys
from score import prun
def recs(L):
    o=[]
    for f,S in L:
        o.append(record(2,5,S['eye'],at_of(S['eye'],S['yaw'],S['pitch']),[G(a,t,(x,h,z),y) for a,t,x,h,z,y in S['m']]))
    return o
if __name__=='__main__':
    L=[(n,*r) for n in(1,6) for r in pickle.load(open('ann_%d.p'%n,'rb'))[:5]]
    P=prun(recs([l[1:] for l in L]))
    for l,p in zip(L,P): 
        s,m=build(l[2]); q=fast(s,l[2]['eye'],at_of(l[2]['eye'],l[2]['yaw'],l[2]['pitch']),m); print(l[0],round(l[1]),q.total,q.same,list(q.clr)[:3],list(q.tot)[:3],'GAME',p)
