from ls import *
# best score for event patterns (s1,s3,s2,i2); photo step kp
def best(PTS,n=36,rounds=4,seed=0,la=None):
    rng=np.random.RandomState(seed); B={p:(-1,None) for p in PTS}
    for r in range(rounds):
        J=[]
        for pt in PTS:
            s1,s3,s2,i2=pt
            for _ in range(n):
                if r==0 or B[pt][1] is None: kp=s3+int(rng.choice([18,19,20,21,22])); x=[1.229,.09,.413,-.025]; w=1.
                else: kp,*x=B[pt][1]; w=.6**r; kp+=int(rng.choice([-1,0,0,0,1]))
                y=[x[0]+.008*w*rng.randn(),x[1]+.1*w*rng.randn(),x[2]+.02*w*rng.randn(),x[3]+.012*w*rng.randn()]; J.append((pt,kp,*y))
        O=prun([recx(pt,kp,*y) for pt,kp,*y in J],n=4)
        for (pt,*z),o in zip(J,O):
            if key(o)>B[pt][0]: B[pt]=(key(o),z)
    return B
def recx(pt,kp,p,la,y,pi):
    s1,s3,s2,i2=pt; q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=np.clip(la,-1,1); E=rs2.eye(q); f=lambda i,j,t:(O3[i],5,float(t),*[float(v) for v in rs2.PATH[i][int(j),:4]])
    return rec(dict(E=E,P=[f(0,s1-4,(kp-s1)/2),f(1,i2,(kp-s2)/2),f(2,s3-4,(kp-s3)/2)]),y,pi,O3[1])
if __name__=='__main__':
    T=time.time(); PTS=eval(sys.argv[1]); B=best(PTS); 
    for p in sorted(B,key=lambda p:-B[p][0]): print(p,round(B[p][0],1),B[p][1][0],[round(float(v),3) for v in B[p][1][1:]])
    print('%.0f s'%(time.time()-T))
