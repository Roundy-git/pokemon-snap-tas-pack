# live.py STATE plan TAG [secs] : ride throw by throw; after each throw the rest of the plan is searched again from the true state
from ride import *
import subprocess
a,f,o=sys.argv[1:4]; secs=sys.argv[4] if len(sys.argv)>4 else '60'; T0=time.time(); pr=lambda *x:print('%4d'%(time.time()-T0),*x,flush=True)
g=G('L'+o,3000); g.load(a); w=ldb(open('st/%s.wb'%a,'rb').read()); w.nrand=0; w.step=0; I=pickle.load(open(f,'rb')); R=[tuple(x) for x in I[1]]; k=0; pr(I[0],R)
sh=(0,)
while R:
    z=cpw(w); L,z=lst(z,R[:1])[:2]; L=[tuple(u) for u in L]; N=len(L)
    if len(R)>1:
        q=R[1]; 
        if q[6]<0: l=lst(z,[(0,0,0,0,0,0,-1)])[0]; L+=[tuple(u) for u in l]; nx=q[:6]+(q[6]+1,)
        else: L+=[(0,0,0)]*4; nx=q
    else: L+=[(0,0,0)]
    g.save(o+'_t'); ok=0
    for tr in range(2):
        ZE,i,note=feed(g,w,L,'L'+o,60)
        if i>=len(L): ok=1; break
        pr('stuck',i,len(L),note[-6:]); g.load(o+'_t')
    if not ok: sys.exit(1)
    w=ZE[i]; pr('rode',k,R[0],show(w)); pr('  ',dv(g,w)[-150:]); sync(w,g); w.nrand=0
    if len(R)==1:
        rx,ry=struct.unpack('>2i',g.e.rd(0x80382C14,8)); v=[g.e.rf(x) for x in (0x80382C28,0x80382C2C,0x80382CB8,0x80382CBC)]; pr('  rx',rx,w.c.rx)
        for z in (w.c,g.z): z.rx,z.ry=rx,ry; z.ax,z.ay,z.sx,z.sy=v
    g.save('%s_%d'%(o,k)); open('st/%s_%d.wb'%(o,k),'wb').write(bytes(w)); R=[nx]+R[2:] if len(R)>1 else []
    if R:
        J=[]; b='/tmp/%s_%d.p'%(o,k); pickle.dump((0,R,I[2]),open(b,'wb'))
        for s in range(4): J.append(subprocess.Popen(['python3','ra.py','st/%s_%d.wb'%(o,k),o,secs,b,str(k*10+s),str((4,20,60,150)[s])],stdout=subprocess.PIPE,text=True))
        Q=[]
        for s,p in enumerate(J):
            t=p.communicate()[0]; h='ra_%s_%d.p'%(o,k*10+s)
            if os.path.exists(h): q=pickle.load(open(h,'rb')); Q.append((q[0],q[1],q[2])); m=re_=t.split('start')[-1][:60]; pr('   plan',m); os.remove(h)
        if not Q: pr('no plan'); sys.exit(1)
        I=max(Q,key=lambda q:q[0]); R=[tuple(x) for x in I[1]]; pr('  best',I[0],len(R),[x[6] for x in R])
    k+=1
pickle.dump((k-1,),open('live_%s.p'%o,'wb')); g.e.close(); pr('done %s_%d'%(o,k-1))
