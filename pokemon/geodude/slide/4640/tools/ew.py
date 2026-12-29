# evolve the aim on real photos, real scorer: ev.py file idx seed secs
import sys; A_=sys.argv; sys.argv=['x','N2']; exec(open('/tmp/w/s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ",""))
import time
q=pickle.load(open('/srv/bz/j/%s.p'%A_[1],'rb'))[int(A_[2])]; ph=q[1]; E=photo_info(ph)['E']; ph0=slot0(ph); r=np.random.default_rng(int(A_[3])); t0=time.time(); P=[]; n=0
while time.time()-t0<float(A_[4]):
    K=[]
    for _ in range(64):
        if len(P)<20 or r.random()<.6: K.append((r.uniform(2.7935,2.7985),r.uniform(.0225,.028)))
        else: g=P[int(len(P)*r.random()**2)]; w=10**(-1.5*r.random())*.012; K.append((g[1][0]+w*r.normal(),g[1][1]+w*r.normal()))
    R=prun([aim(ph0,E,*k) for k in K]); n+=64
    P+=[(s['score'],k,s['clr'][:2]) for s,k in zip(R,K)]; P.sort(key=lambda x:-x[0]); P=P[:400]
print('ev',A_[1],A_[2],[round(e,1) for e in E],n,[ (p[0],round(float(p[1][0]),5),round(float(p[1][1]),5),p[2]) for p in P[:3]],'n>=%d:%d'%(P[0][0]-10,sum(p[0]>=P[0][0]-10 for p in P))); pickle.dump(P,open('/tmp/w/ew_%s_%s_%s.p'%(A_[1],A_[2],A_[3]),'wb'))
