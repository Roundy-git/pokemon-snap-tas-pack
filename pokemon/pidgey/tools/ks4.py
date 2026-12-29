from ks import *
from multiprocessing import Pool
import random,time
P0=[(599, 1), (618, 1), (639, 1), (662, 1), (683, 1), (702, 1), (723, 1), (753, -1), (799, 1), (821, 1), (916, -1), (986, -1)]
def st(P):
    Z,d=sim(P); c=next((n for n in Z if Z[n]>=-2469.5),9999); a=next((n for n in Z if Z[n]>=-2377.5),9999); return c,a,Z.get(1483,0),d
def run(s):
    random.seed(s); b0=st(P0); T=(b0[0],b0[1]+10,b0[2]+3); t=time.time(); out={}
    while time.time()-t<40:
        P=list(P0); 
        if s%3: P=sorted(random.choice([(599,-1),(598,1),(597,-1),(599,1)]) if i==0 else (p[0],random.choice((1,-1))) for i,p in enumerate(P))
        N=s%2 and 10 or 12
        while len(P)>N: P.pop(random.randrange(7,len(P)))
        def cost(P):
            if any(P[i+1][0]-P[i][0]<19 for i in range(len(P)-1)) or P[0][0]<598 or P[-1][0]>1250: return 1e6
            c,a,z,d=st(P); return abs(c-T[0])*3+abs(a-T[1])+abs(z-T[2])*.5+(0 if (sum(p[1] for p in P)%4)==(sum(p[1] for p in P0)%4) else 1e4)
        c=cost(P); 
        for i in range(2500):
            Q=list(P); j=random.randrange(len(Q)); r=random.random()
            if r<.75: Q[j]=(Q[j][0]+random.choice((-1,1))*random.choice((1,1,2,4,10,30)),Q[j][1])
            elif r<.9: k=random.randrange(len(Q)); Q[j]=(Q[j][0],-Q[j][1]); Q[k]=(Q[k][0],-Q[k][1])
            else: Q[j]=(random.randrange(598,1200),Q[j][1])
            Q.sort(); q=cost(Q)
            if q<=c or random.random()<math.exp((c-q)/(3*(1-i/2500)+.05)): P,c=Q,q
            if c<2.5: break
        if c<4: out[str(P)]=(round(c,1),len(P),st(P),P)
    return list(out.values())
if __name__=='__main__':
    print('base',st(P0))
    with Pool(4) as p: R=sum(p.map(run,range(4)),[])
    R.sort(key=lambda r:(r[1],r[0]))
    for r in R[:12]+[r for r in R if r[1]==12][:4]: print(r)
