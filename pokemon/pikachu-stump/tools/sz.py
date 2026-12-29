from pl import *
P=[];Q=[]
for m in np.arange(3.77,3.885,.006):
    for n,(s,y) in dict(A=(A,YA),B=(B,YB)).items():
        yw,pt=aimat(m,s+[0,55,0])
        for a,T in ((2,63),(6,36)):
            for t in np.arange(0,T,3): P.append(rec(m,yw,pt,[(a,t,s,y,5)])); Q.append((round(m,3),n,a,int(t)))
R=prun(P,n=4); o=sorted(zip([r['clr'][0] for r in R],Q),reverse=True)
for n in 'AB':
    for a in (2,6): print(n,a,[x for x in o if x[1][1]==n and x[1][2]==a][:8])
