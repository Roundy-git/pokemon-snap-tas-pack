# bm.py startworld tag secs depth stall : beam search leading S3 and S2 to the goal
from ride import ldb
from ss import *
import multiprocessing as mp,os
GX,GZ=eval(os.environ.get("GXZ","655,1335"))
import os
for k_ in ('MCOST','TCOST'):
    if k_ in os.environ: C.c_float.in_dll(VL,k_).value=float(os.environ[k_])
SZ=C.sizeof(W3)
def ex(a):
    B,secs,seed,K,per,stall=a; nb=len(B); b=(W3*nb)(*[ldb(x) for x in B]); oa=(Act*K)(); ow=(W3*K)(); os_=(fl*K)(); op=(it*K)()
    n=VL.expand(co.c,b,nb,C.c_double(secs),C.c_ulonglong(seed),fl(GX),fl(GZ),oa,ow,os_,op,K,per,stall); return [(os_[i],AT(oa[i]),bytes(ow[i]),op[i]) for i in range(n)]
if __name__=='__main__':
    s,tag,secs,D,stall=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); w=ldb(open(s,'rb').read()); w.nrand=0; w.step=0; C.c_float.in_dll(VL,'M0').value=w.c.m; P=mp.Pool(4); beam=[(0,bytes(w),[])]; seed=int(time.time())%9999*100
    done=[]
    for d in range(D):
        R=P.map(ex,[([b[1] for b in beam],secs/D-.1,seed+10*d+i,50,5,stall) for i in range(4)]); O=sorted([x for r in R for x in r],key=lambda q:q[0]); nb=[]; cnt={}
        for x in O:
            if cnt.get(x[3],0)>=5: continue
            cnt[x[3]]=cnt.get(x[3],0)+1; nb.append((x[0],x[2],beam[x[3]][2]+[x[1]]))
            if len(nb)==40: break
        beam=nb; z=ldb(beam[0][1]); print(d,round(beam[0][0]),show(z)[:16],'step',z.step,'nr',z.nrand,[(SN[v.st],round(v.x),round(v.z)) for v in (z.v[4],z.v[5])],beam[0][2][-1],flush=True); done+=beam
        pickle.dump(sorted(done,key=lambda q:q[0])[:60]+beam,open('bm_%s.p'%tag,'wb'))
