import pickle,numpy as np
for i in(0,1):
    R=pickle.load(open('/tmp/sy/railb%d.p'%i,'rb')); best=[]
    P=np.array([(*o[-1][0],) for *_,o in R if o and o[-1][0][1]>200 and o[-1][0][0]>-99999]) if 0 else None
    # cart relative to scyther 2 loop: use loop points in block b0 frame
    Lp=np.array([o[-1][0] for b,c,l,m,o in R if b==0x800f5ab0 and o and 300<o[-1][0][0]<1500 and o[-1][0][1]>200]); print(len(Lp),Lp.min(0),Lp.max(0))
    for b,c,l,m,o in R[::20]:
        if b==0x800f5ab0 and c>.36:
            d=np.linalg.norm(Lp+[0,245,0]-m,axis=1); d2=np.linalg.norm(Lp+[0,210,0]-m,axis=1); print(i,round(c,3),l,np.round(m),d.min().round(),d2.min().round())
