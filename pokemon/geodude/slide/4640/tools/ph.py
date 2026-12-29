# which turn phase and cart shift suit this slide: ph.py file idx t yaw dE secs
import sys; A_=sys.argv; sys.argv=['x','N2']; exec(open('/tmp/w/s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ",""))
import time
q=pickle.load(open('/srv/bz/j/%s.p'%A_[1],'rb'))[int(A_[2])]; ph=q[1]; E=photo_info(ph)['E']; ph0=slot0(ph); r=np.random.default_rng(1)
b=list(struct.unpack('>I5f',ph0[0x20:0x38]))
for a in eval(A_[3]):
    t,yaw,dE=a; c=list(b); dt=(t-b[1])/.7; c[1]=t; c[5]=yaw; c[2]+=.27*dt; c[4]+=.45*dt; p=ph0[:0x20]+struct.pack('>I5f',*c)+ph0[0x38:]; EE_=(E[0]+dE*.78,E[1],E[2]+dE*.63); P=[]; t0=time.time()
    while time.time()-t0<float(A_[4]):
        K=[]
        for _ in range(48):
            if len(P)<20 or r.random()<.25: K.append((r.uniform(2.78,2.83),r.uniform(-.012,.035)))
            else: g=P[int(len(P)*r.random()**2)]; w=10**(-1.5*r.random())*.012; K.append((g[1][0]+w*r.normal(),g[1][1]+w*r.normal()))
        P+=[(s['score'],k,s['clr'][:2],s['tot'][0]) for s,k in zip(prun([aim(p,EE_,*k) for k in K]),K)]; P.sort(key=lambda x:-x[0]); P=P[:40]
    print('ph',a,len(P),P[0][0],[round(float(z),4) for z in P[0][1]],P[0][2:],flush=True)
