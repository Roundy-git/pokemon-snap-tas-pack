# wq.py state pool mins seed [pnew] : new starts and polishing, shared pool
from raq import *
def offs(w,R,T):
    z=fin(w,R,T); b=shot(z); L=[i for i,v in enumerate(z.v) if v.st>=EMG]; mi=L[max(0,b[3].idx)] if b[3] else L[0]; v=z.v[mi]; y,p=angles(eye(z),(v.x,v.y+45,v.z)); return ((b[1]-y+math.pi)%(2*math.pi)-math.pi,b[2]-p,mi),b[0]-60*z.nrand
def pool_(pool):
    # one entry per family (same throw count and close score), so the pool does not fill with copies
    o=[];C_={}
    for f in sorted(glob.glob(pool+'/*.p'),reverse=True):
        try: q=pickle.load(open(f,'rb'))
        except Exception: continue
        k=(len(q[1]),q[1][0][0],round(q[1][0][2]/25),round(q[1][0][3]/25))
        if C_.get(k,0)>=3: continue
        C_[k]=C_.get(k,0)+1; o.append(f)
        if len(o)>=40: break
    return o
if __name__=='__main__':
    st_,pool,mins,seed=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); cap=float(sys.argv[6]) if len(sys.argv)>6 else 1.17; C.c_float.in_dll(VL,'MCAP').value=cap; import raq; raq.CAP=cap; pn=float(sys.argv[5]) if len(sys.argv)>5 else .4; w=ldb(open('st/%s.wb'%st_,'rb').read()); w.nrand=0; w.near=1e9; w.step=0; rg=random.Random(seed*771+int(time.time())); os.makedirs(pool,exist_ok=True); t0=time.time(); k=int(time.time()*10)%10000000
    def put(B):
        z=fin(w,B[1],B[2]); b=shot(z); s=b[0]-60*z.nrand; pickle.dump((s,B[1],B[2],B[3],b[0]),open('%s/%05d_%d_%d.p'%(pool,max(0,s),int(time.time())%1000000,seed),'wb')); return s
    while time.time()-t0<mins*60-15:
        P=pool_(pool)
        if len(P)<4 or rg.random()<pn:
            L=[]
            for _ in range(5):
                k+=1; R=[(rg.choice((0,1,2)),12,rg.randint(-70,70),rg.randint(-70,70),0x8000,rg.choice((0,2)),-rg.randint(0,10)) for _ in range(rg.randint(2,7))]; v,R,T,ev=panq(w,R,rg.randint(70,300),3,k,500)
                if fin(w,R,T): o,s=offs(w,R,T); L.append((s,R,T,o))
            if not L: continue
            L.sort(key=lambda q:-q[0]); s,R,T,o=L[0]; B,ev=refine(w,R,T,o,12,250,rg); 
            if B[0]<4900: put(B); continue
            B,ev=refine(w,*B[1:4],12,90,rg); put(B)
        else:
            q=pickle.load(open(P[min(len(P)-1,int(rg.expovariate(1/8.)))],'rb')); o,s=offs(w,*q[1:3]); B,ev=refine(w,q[1],q[2],o,14,rg.choice((25,60,120,220)),rg); put(B)
