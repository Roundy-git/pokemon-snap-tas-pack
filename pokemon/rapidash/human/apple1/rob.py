# rob.py seed secs s7 : centre of the plan with the largest chance to beat 5680 under human errors (simulated scorer, +50)
from mm import *
sd,sec,p8=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]); r0=np.random.RandomState(5); NS=60
E=[dict(a1=int(r0.rand()<p8),e2=int(round(.8*r0.randn())),e4=int(round(.8*r0.randn())),R=int(round(1.6*r0.randn())),M=int(round(1.*r0.randn())),p=.003*r0.randn(),la=.04*r0.randn()) for _ in range(NS)]
def chance(x,S=E,thr=5635,vals=False):
    mM,mR,mL,K0,p0,la0,h0=x; V=[]
    for e in S:
        T1=61 if e['a1'] else 59; h=int(h0)+e['e2']; g=int(round(mL))+e['e4']-h-128
        if g<1: V.append(0); continue
        TR=min(int(round(mR))+e['R'],10**6); TM=int(round(mM))+e['M']; b=-9e3
        for K in (2*int(K0/2)-2,2*int(K0/2),2*int(K0/2)+2):
            pL,pM,pR=K-h-128-g,K-TM,K-TR
            if min(pL,pM,pR)<4 or max(pL,pM,pR)>126: continue
            v=sc((T1-4+g,pL),(TM-4,pM),(TR-4,pR),p0+e['p']+.0008*(K-316),la0+e['la'],'L',4,(-.035,))
            b=max(b,v)
            if not vals and b>thr: break
        V.append(b)
    return V if vals else sum(1/(1+math.exp(-(v-thr)/25)) if v>0 else 0 for v in V)/len(V)
if __name__=='__main__':
    rng=np.random.RandomState(sd); T0=time.time(); x0=[249.,296.,299.,316.,1.2275,.19,169.]; B=(chance(x0),x0); print('TAS centre %.3f'%B[0]); C=B; n=0
    while time.time()-T0<sec:
        f=1-(time.time()-T0)/sec; x=list(C[1]); w=[2.5,1.5,1.2,2.5,.008,.2,0]
        for i in range(6):
            if rng.rand()<.45: x[i]+=w[i]*rng.randn()*(.4+f)
        n+=1; v=chance(x)
        if v>C[0] or rng.rand()<math.exp((v-C[0])/(.006*f+.001)): C=(v,x)
        if v>B[0]: B=(v,x)
    print(n,'best %.3f'%B[0],[round(float(t),4) for t in B[1]]); pickle.dump(B,open('rob_%d.p'%sd,'wb'))
