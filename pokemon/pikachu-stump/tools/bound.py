from pl import *; from path import PA
def go(P,Q,top=4):
    R=prun(P,n=4); return sorted(zip([r['clr'][0] for r in R],[r['tot'][0] for r in R],Q),reverse=True)[:top]
P=[];Q=[]
for m in np.arange(3.838,3.853,.003):
    yw,pt=aimat(m,A+[0,55,0])
    for a,T in ((2,63),(6,36),(5,120),(8,35)):
        for t in np.arange(0,T,1.): P.append(rec(m,yw,pt,[(a,t,A,YA,5)])); Q.append(('A',round(float(m),3),a,float(t)))
for a in (2,6,5,8): 
    i=[k for k in range(len(P)) if Q[k][2]==a]; print('main A anim',a,go([P[k] for k in i],[Q[k] for k in i],2),flush=True)
P=[];Q=[]
for m in np.arange(3.785,3.81,.006):
    yw,pt=aimat(m,B+[0,55,0])
    for a,T in ((2,63),(6,36),(5,120),(8,35)):
        for t in np.arange(0,T,1.): P.append(rec(m,yw,pt,[(a,t,B,YB,5)])); Q.append(('B',round(float(m),3),a,float(t)))
print('stump B',go(P,Q),flush=True)
P=[];Q=[]
for k in PA:
    for u,x,y,z,yy in PA[k][::3]:
        s=np.array([x,y,z])
        for m in np.arange(3.70,3.95,.03):
            yw,pt=aimat(m,s+[0,55,0])
            for a,T in ((4,(0,5,10)),(5,(0,30,60,90))):
                for t in T: P.append(rec(m,yw,pt,[(a,t,s,yy,0)])); Q.append((k,u,round(float(m),3),a,t))
print('on paths',len(P),go(P,Q,8))
