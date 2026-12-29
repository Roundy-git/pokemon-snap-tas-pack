from ph import *
import time
rng=np.random.default_rng(1); A=[];ta=tb=tc=0; bnd=[]
for D in ['gr1','gx0','gx1','gx2','gx3']:
    rec=open(f'/srv/bz/w/{D}/ph','rb').read()
    for i in range(len(rec)//0x3a0):
        R=rec[0x3a0*i:0x3a0*(i+1)]; s=extract(open(f'/srv/bz/w/{D}/{i}.ram','rb').read()); m=meta(R); f=np.frombuffer(R,'>f4',8).astype(float); prep(s); fast(s,f[2:5],f[5:8],m)
        for k in range(20):
            e=f[2:5]+rng.normal(0,[40,10,40]); a=f[5:8]+e-f[2:5]+rng.normal(0,[3,1.,3])/3; 
            t=time.perf_counter(); x=shoot(s,e,a,m); t1=time.perf_counter(); y=fast(s,e,a,m); t2=time.perf_counter(); z=fast(s,e,a,m,99999); t3=time.perf_counter(); ta+=t1-t;tb+=t2-t1;tc+=t3-t2; A.append(x.total-y.total); bnd.append(z.total-x.total)
A=np.array(A);n=len(A);bnd=np.array(bnd); print(n,'full %.2f ms, fast %.2f ms, bound only %.2f ms'%(ta/n*1e3,tb/n*1e3,tc/n*1e3),'equal %.3f'%(A==0).mean(),'within 10 %.3f'%(abs(A)<=10).mean(),'worst',A.min(),A.max(),'bound below true:',(bnd<0).mean(),bnd.min())
