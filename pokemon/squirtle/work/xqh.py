# xq.py state pool secs seed pnew cap : fast C search, then the real picture score
from wq import *
if __name__=='__main__':
    st_,pool,secs,seed,pn,cap=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); import raq; raq.CAP=cap; mc_=C.c_float.in_dll(VL,'MCAP'); C.c_float.in_dll(VL,'HITP').value=float(sys.argv[7]); C.c_float.in_dll(VL,'HITB').value=float(sys.argv[8]); w=ldb(open('st/%s.wb'%st_,'rb').read()); w.nrand=0; w.near=1e9; w.step=0; rg=random.Random(seed*771+int(time.time())); os.makedirs(pool,exist_ok=True); t0=time.time()
    while time.time()-t0<secs-6:
        P=pool_(pool); left=secs-(time.time()-t0); k=rg.randrange(1<<40); mc_.value=cap
        if len(P)<4 or rg.random()<pn:
            mc_.value=rg.choice((1.10,1.12,1.14,cap)) if cap>1.14 else cap
            R=[(rg.choice((0,1,2)),12,rg.randint(-70,70),rg.randint(-70,70),0x8000,rg.choice((0,2)),-rg.randint(0,8)) for _ in range(rg.randint(3,8))]; v,R,T,ev=panq(w,R,rg.randint(70,250),min(16,left-5),k,350); T0=90
        else:
            q=pickle.load(open(P[min(len(P)-1,int(rg.expovariate(1/7.)))],'rb')); R,T=q[1:3]; T0=rg.choice((20,60,120))
            if rg.random()<.6: v,R,T,ev=panq(w,R,T,min(8,left-5),k,rg.choice((30,80,160)))
        z=fin(w,R,T)
        if z is None: continue
        o,s=offs(w,R,T); 
        if s<4300: continue
        left=secs-(time.time()-t0); B,ev=refine(w,R,T,o,max(3,min(12,left-2)),T0,rg); z=fin(w,B[1],B[2]); b=shot(z); s=b[0]-60*z.nrand; pickle.dump((s,B[1],B[2],B[3],b[0]),open('%s/%05d_%d_%d.p'%(pool,max(0,s),int(time.time())%1000000,seed),'wb'))
