import random,math
V={0:3.32,1:2.65,2:2.02,3:2.65}
def sim(P,N1=1520):
    z=-2614.3; d=0; lock=0; old=0; prs=dict(P); Z={}; mv=0
    for n in range(592,N1):
        # n: step number after input
        if lock==0 and n in prs: d=(d+prs[n])%4; z+=V[old]; lock=17
        elif lock>2: lock-=1
        elif lock==2: z+=2.65; lock=1
        elif lock==1: z+=V[old]; lock=0; old=d
        else: z+=V[d]; old=d
        Z[n]=z
    return Z,d
def ev(P,tgt,full=False):
    Z,d=sim(P); c=next(n for n in Z if Z[n]>=-2469.5); a=next((n for n in Z if Z[n]>=-2377.5),9999); ph=597+tgt[2]
    e=(abs(ph-c-tgt[1])+.35*abs(ph-a-tgt[0])+.6*abs(Z[ph]-tgt[3])+(0 if d==2 else 200))
    e+=sum(20 for i in range(len(P)-1) if P[i+1][0]-P[i][0]<19)+(50 if P[-1][0]>ph-150 else 0)+(30 if P[0][0]<597 else 0)
    return (e,ph-c,ph-a,Z[ph],d) if full else e
def opt(K,tgt,seed,it=6000):
    R=random.Random(seed); best=None
    for rs in range(6):
        P=[]; n=597
        for i in range(K): n+=19+int(R.random()**2*40); P.append([n,R.choice((1,1,-1))])
        P[-1][0]=max(P[-1][0],P[-2][0]+R.randint(19,300)) if K>1 else P[-1][0]
        C=ev(P,tgt)
        for k in range(it):
            Q=[list(p) for p in P]; i=R.randrange(K); m=R.random()
            if m<.5: Q[i][0]+=R.choice((-1,1,-2,2,-5,5,-20,20))
            elif m<.8:
                dd=R.choice((-1,1,-3,3,-10,10)); 
                for j in range(i,K): Q[j][0]+=dd
            else:
                Q[i][1]*=-1
                if R.random()<.5: Q[R.randrange(K)][1]*=-1
            s=ev(Q,tgt); T=8*(1-k/it)+.01
            if s<C or R.random()<math.exp((C-s)/T): P,C=Q,s
            if best is None or C<best[0]: best=(C,[tuple(p) for p in P])
    return best
if __name__=='__main__':
    import sys
    tgt=eval(sys.argv[1])
    for K in range(5,14):
        b=opt(K,tgt,1); print(K,round(b[0],1),[(p[0],'RL'[p[1]<0]) for p in b[1]],[round(x,1) for x in ev(b[1],tgt,True)[1:]])
