from ann import *
import sys
def job(a): S,seed,side,secs=a; return run((seed,secs,side,(-1900,150),PUSH),S)[:2]
if __name__=='__main__':
    n=int(sys.argv[1]); side=[6] if n==1 else [0,1,3,4,5,6]; R=pickle.load(open('ann_%d.p'%n,'rb'))
    J=[(R[k][1],int(sys.argv[2])+k,side,52) for k in range(2)]
    with Pool(2) as p: Q=p.map(job,J)
    R=sorted([r[:2] for r in R]+Q,key=lambda r:-r[0])[:6]; pickle.dump(R,open('ann_%d.p'%n,'wb'))
    for f,S in R[:2]: print(n,round(f),'eye',np.round(S['eye']),[(NAME[q[0]],q[1],round(math.dist((q[2],q[4]),(S['eye'][0],S['eye'][2])))) for q in S['m']])
