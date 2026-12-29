# s3.py seed mins : polish pool plans with the picture itself -> pool2/
from real import *; import glob
CT_=C.CFUNCTYPE(fl,C.c_void_p,fl,fl); NC=[0,0,0]
def smt(r,ps=1300):
    u=[(c/t)*(200+800*min(c,768)/768) if t>0 and c>4 else 0 for c,t in zip(r.clr[:3],r.tot[:3])]; return r.total and (2*(ps+u[0])+sum(u[1:]))
SM=0
def val(z,y,pt,ex=False,lite=False):
    M=scene(z)
    if M is None: return 0,0,0
    e=tuple(z.c.eye); a=[math.atan2(m['pos'][0]-e[0],m['pos'][2]-e[2]) for m in M]; o=sorted(range(3),key=lambda i:abs((a[i]-y+math.pi)%(2*math.pi)-math.pi)); b=(0,y,pt)
    for k in o[:1] if not ex else o:
        s,m=compose('volcano',z.c.blk,[M[k]]+[M[j] for j in range(3) if j!=k],e); f=lambda y,p:(lambda r:smt(r,1300 if M[k]['anim']==6 else 500))(fast(s,e,at_of(e,y,p),m)) if SM else fast(s,e,at_of(e,y,p),m).total
        q=max((f(y+dy,pt+dp),y+dy,pt+dp) for dy in ((0,) if lite else (-.04,0,.04)) for dp in ((0,) if lite else (-.12,-.08,-.04,0,.04))); st=.0125 if lite else .025
        while st>.006:
            c=max((f(q[1]+i*st,q[2]+j*st),q[1]+i*st,q[2]+j*st) for i,j in ((1,0),(-1,0),(0,1),(0,-1)))
            if c[0]>q[0]: q=c
            else: st/=2
        b=max(b,q)
    return b
def cb(p,y,pt):
    t=time.time(); z=W3.from_address(p); r=val(z,y,pt,False,True)[0]; NC[0]+=1; NC[1]+=time.time()-t; return float(r-6600 if r else -2500)
KEEP=CT_(cb)
if __name__=='__main__':
    SM=1; sd,mins=int(sys.argv[1]),float(sys.argv[2]); os.makedirs('pool2',exist_ok=True); rg=random.Random(sd+int(time.time())); t0=time.time(); k=sd*100000+int(time.time())%99999; AL.setcb(KEEP); W={}; C.c_float.in_dll(AL,'GAP').value=150
    while time.time()-t0<mins*60:
        k+=1; P=[(int(os.path.basename(f).split('_')[0]),f) for f in glob.glob('pool2/*.p')]; Q=sorted(glob.glob('pool/*.p'))[:14]
        if len(P)>=6 and rg.random()<.65: P.sort(reverse=True); f=P[min(len(P)-1,int(rg.expovariate(.25)))][1]
        else: f=Q[min(len(Q)-1,int(rg.expovariate(.2)))]
        n=os.path.basename(f).split('_')[1]; o=pickle.load(open(f,'rb'))
        if n not in W: w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; W[n]=w
        r=anneal(W[n],o[1],3,o[2],25,k,rg.choice([15,40,90])); L,z=steps(W[n],r[1],r[2],r[3])
        if z.nrand>0 or r[0]<-2500: continue
        a_=geo2(z); b=val(z,a_[1],a_[2],True); f2='pool2/%05d_%s_%d.p'%(b[0],n,k)
        if f.startswith('pool2') and b[0]<=int(os.path.basename(f).split('_')[0]): continue
        pickle.dump((r[0],r[1],r[2],r[3],b),open(f2,'wb')); print(round(time.time()-t0),f[:12],b[0],len(r[1]),r[4],NC[0],round(1000*NC[1]/max(1,NC[0]),1),'ms',flush=True)
