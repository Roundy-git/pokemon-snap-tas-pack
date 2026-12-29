import pickle
from pred import adv,r100
S,D,EV,T=pickle.load(open('seed95.p','rb')); s1=S[1]
tot2=sum(D[1:148]); tot3=sum(D[1:266])+4
f=lambda n:r100(adv(s1,n))
print('check',f(tot2+1),f(tot3+1))
print('known R 53,51:',f(tot2+1-8),f(tot2+1-16))
for d2 in range(-14,16):
    if f(tot2+1+4*d2)>=70: print('dR2',d2,'dR3 good',[d3 for d3 in range(-25,2) if f(tot3+1+4*(d2+d3))>=70])
