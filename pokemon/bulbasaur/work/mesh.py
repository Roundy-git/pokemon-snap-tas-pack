import pickle,numpy as np
M={}
for i in range(4): M.update(pickle.load(open('/srv/bb/s/mk%d.p'%i,'rb')))
T=M.pop('terrain'); print(len(M)); t=T[0]; print(t.reshape(-1,3).min(0),t.reshape(-1,3).max(0),len(t))
for a,ts in ((0,(0,40)),(1,(0,100,200)),(4,(0,20)),(5,(20,40)),(6,(0,15,30,45,60)),(7,(5,)),(8,(5,40,80,120)),(9,(0,20,40,60,80,100,120,140,160))):
    for q in ts:
        m=M[(a,float(q))][0].reshape(-1,3); print(a,q,m.min(0).round(),m.max(0).round())
