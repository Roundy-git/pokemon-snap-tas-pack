import sys,time,json; sys.path.insert(0,'/srv/bz/score')
from ph import *
import score as G
rng=np.random.default_rng(5); PH=[];M=[]
N=int(sys.argv[1])
for D in ['gr1','gx0','gx1','gx2','gx3']:
    rec=open(f'/srv/bz/w/{D}/ph','rb').read()
    for i in range(len(rec)//0x3a0):
        R=rec[0x3a0*i:0x3a0*(i+1)]; s=extract(open(f'/srv/bz/w/{D}/{i}.ram','rb').read()); m=meta(R); f=np.frombuffer(R,'>f4',8).astype(float); e0=f[2:5];a0=f[5:8]
        for k in range(N):
            e=e0+rng.normal(0,[40,10,40]); d=a0-e0; n=np.linalg.norm(d); yaw=np.arctan2(d[0],d[2])+rng.normal(0,.05); pt=np.arcsin(d[1]/n)+rng.normal(0,.03)
            a=e+n*np.array([np.sin(yaw)*np.cos(pt),np.sin(pt),np.cos(yaw)*np.cos(pt)]); q=np.r_[e,a].astype('>f4'); r=shoot(s,q[:3],q[3:],m); PH.append(R[:8]+q.tobytes()+R[0x20:]); M.append((D,i,r,m))
t=time.time(); T=G.prun(PH,4); print('game scored',len(PH),'in',round(time.time()-t,1),'s')
import pickle; pickle.dump([(D,i,r.total,g['score'],[list(getattr(r,k))[:m.n] for k in('px','clr','tot','ctr')],[g[k][:m.n] for k in('px','clr','tot','pic')]) for (D,i,r,m),g in zip(M,T)],open('pert.pkl','wb'))
d=np.array([r.total-g['score'] for (_,_,r,_),g in zip(M,T)]); print('diff percentiles',np.percentile(d,[1,5,25,50,75,95,99]),'within 20: %.3f within 50: %.3f'%((abs(d)<=20).mean(),(abs(d)<=50).mean()),'same framed',np.mean([bool(r.framed)==(1 if 1 else 0) for (_,_,r,_) in M]))
by={}
for (D,i,r,m),x in zip(M,d): by.setdefault((D,i),[]).append(int(x))
for k,v in by.items():
    if max(map(abs,v))>30: print(k,v)
