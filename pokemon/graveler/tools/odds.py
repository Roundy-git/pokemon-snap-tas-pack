import pickle,numpy as np,random; from gdg import *
random.seed(3); R,P,Q=pickle.load(open('/tmp/w/rmu.p','rb')); base=P[0]
_,L,_=pickle.load(open('/tmp/w/re_y33.p','rb')); ey={l[0]:l[3] for l in L}; T=(12.3,12.6,12.9,13.2,13.5); N=300
J=[];ph=[]
for t in T:
    b=base
    for k in(0,3,4): b=setpk(b,k,t=t)
    for sg in(.003,.006):
        for _ in range(N):
            off=random.uniform(-6,6); u=341.6+off+(t-12.3)/.6; i=int(u); w=u-i; E=[ey[i][q]*(1-w)+ey[i+1][q]*w for q in range(3)]
            Y=-3.0725+.0026*(u-341.6)+random.gauss(0,sg); q=.266+random.gauss(0,sg)
            J.append((t,sg)); ph.append(setf(b,8,*E,E[0]+20*math.cos(q)*math.sin(Y),E[1]+20*math.sin(q),E[2]+20*math.cos(q)*math.cos(Y)))
o=prun(ph); D={}
for j,x in zip(J,o): D.setdefault(j,[]).append(x['score'])
for k,v in D.items(): print(k,'median',np.median(v),'max',max(v),{h:round(sum(z>=h for z in v)/len(v)*100,1) for h in(5930,5950,5960,5970,5980)})
