import pickle,sys
from pred import adv,r100
for b in sys.argv[1:]:
    S,D,EV,T,RR=pickle.load(open('sd_%s.p'%b,'rb')); 
    print(b,'draws R:',D[95:110],'noR:',D[10:20],'at spawn',D[EV[2]-2:EV[2]+2],D[EV[3]-2:EV[3]+1])
    s1=S[1]; t2=sum(D[1:EV[2]-1]); t3=sum(D[1:EV[3]-1]); f=lambda n:r100(adv(s1,n))
    print(' cand2',[f(t2+k) for k in range(0,6)],'cand3',[f(t3+k) for k in range(0,6)])
    print(' k:', [(d2,[d3 for d3 in range(-12,3) if f(t3+1+4*(d2+d3))>=70]) for d2 in range(-12,13) if f(t2+1+4*d2)>=70])
