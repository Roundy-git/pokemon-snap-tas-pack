from judge import *
F=sorted(glob.glob('old/pool2_a/*q3804*.p'),reverse=True)[:40]
def f(a):
    p,s=a; r=pickle.load(open(p,'rb')); A=[tuple(x) for x in r[1]]; q=list(A[0])
    if q[2]<0: return
    q[1]=max(1,q[1]-3); q[6]+=3; A[0]=tuple(q); o=ann2(ld('q3804'),A,40,s,30); _,z=steps(ld('q3804'),o[1],o[2]); b=pic(z)
    pickle.dump(tuple(o[:3]),open('pool/%05d_q3804_%d.p'%(9999-o[0],s),'wb'))
    if b[0]>=5950: pickle.dump((*o[:3],b),open('pool2/%05d_q3804_%d.p'%(b[0],s),'wb'))
    return b[0]
with mp.Pool(4) as P: print(sorted([x for x in P.map(f,[(p,i*31+7) for i,p in enumerate(F)],1) if x],reverse=True))
