import pickle,numpy as np
A=[o for o in pickle.load(open('/tmp/w/bz/a5b.p','rb')) if o[2][0]!=0]; B=[o for o in pickle.load(open('/tmp/w/bz/a5.p','rb')) if o[2][0]!=0]
O=A+[b for b in B if b[0]>A[-1][0]]; O.sort(key=lambda o:o[0]); CC=np.array([0,.1,.25,.4,.5,.6,.75,.9,1.]); PP=np.arange(.102,.5725,.001)
E=np.zeros((len(PP),9,3))
for j,c in enumerate(CC):
    s=[o for o in O if abs(o[1]-c)<1e-3]; x=[o[0] for o in s]
    for k in range(3): E[:,j,k]=np.interp(PP,x,[o[2][k] for o in s])
Hp=np.interp(PP,[o[0] for o in O],[ (o[3]+np.pi) for o in O]); 
C2=np.linspace(0,1,21); E2=np.zeros((len(PP),21,3))
for i in range(len(PP)):
    for k in range(3): E2[i,:,k]=np.interp(C2,CC,E[i,:,k])
# base rate: ride log with view backwards (cos=-1 -> .75)
g=[x[0] for x in pickle.load(open('/tmp/w/bz/g1.p','rb')) if x[0]['k']==5]; p=np.array([s['p'] for s in g]); l=np.array([s['ls'] for s in g]); m=(p[5:]-p[:-5])/(l[5:]-l[:-5]); pm=(p[5:]+p[:-5])/2
R=np.interp(PP,pm,m)/.75
np.savez('rails.npz',E=E2,P=PP,H=Hp,R=R); print(E2.shape,R[::40],Hp[::40]); print(p[-1])
