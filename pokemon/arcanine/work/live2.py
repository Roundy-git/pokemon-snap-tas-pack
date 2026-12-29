# live2.py state planfile k out [back]: play first k acts in the game (k=len: also up to 'back' steps before photo); write synced world + rest plan
import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *
def cmpw(g,H,n=14,PL=[]):
    """compare the game's Pokemon with simulator worlds by step (reads can be a step off)"""
    of=OFFW[g.z.blk]; D=[[],[],[]]; t1=g.z.t
    while g.z.t-t1<n:
        u=PL[g.z.t-t1]
        if g.step(bn(u[0]),*u[1:])!=1: continue
        for c,a in enumerate(mons3(g)):
            O=[]
            for l in (0,1,-1):
                y=H.get(g.z.t-l)
                if y is None: continue
                v=sorted(y.v,key=lambda v:v.seq)[c]
                if v.an!=AK.get(a['an']): continue
                O.append((math.hypot(a['x']-of[0]-v.x,a['z']-of[1]-v.z)+(.0 if l==0 else .3 if l==1 else .6),a['x']-of[0]-v.x,a['z']-of[1]-v.z,l,a['at']-v.at,(a['yaw']-v.yaw+math.pi)%(2*math.pi)-math.pi))
            if O: D[c].append(min(O))
    return D
if __name__=='__main__':
    n,f,k,o=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; r=pickle.load(open(f,'rb')); w=ld(n); A,bt=r[1],r[2]; back=int(sys.argv[5]) if len(sys.argv)>5 else 46
    LL,zf=steps(w,A,bt); L=steps(w,A[:k])[0] if k<len(A) else LL[:len(LL)-back]; N0=len(L); L=(LL+[(0,0,0)]*60)[:N0+4]
    g=G('lv'+o,100); g.load(n); t0=time.time(); ZE,i,note=feed(g,w,L,o,75,Nmin=N0)
    print('steps',i,'of',N0,'notes',[x for x in note if len(x)==3 and x[1]=='throw'][-3:],'last',g.last,round(time.time()-t0))
    if i<N0: print('NOT DONE',note[-4:])
    Z=cpw(ZE[min(i,len(ZE)-1)]); C.memmove(C.byref(Z.c),C.byref(g.z),C.sizeof(g.z)); g.save(o)
    PL=(LL+[(0,0,0)]*60)[i:i+30]; H={}; q=cpw(ZE[i]); H[q.c.t]=cpw(q); H[ZE[i-1].c.t]=ZE[i-1]
    for u in PL: wstep(q,*u); H[q.c.t]=cpw(q)
    D=cmpw(g,H,14,PL); od=sorted(range(3),key=lambda i:Z.v[i].seq)
    for i_,d in zip(od,D):
        v=Z.v[i_]
        if not d: print('  NOTHING MATCHES',SN[v.st],v.at); continue
        m_=lambda j:float(np.median([x[j] for x in d])); print('  off',round(m_(1),1),round(m_(2),1),'turn',round(m_(5),2),'time',round(m_(4),2),SN[v.st],round(v.at,1),'%d reads'%len(d))
    g.load(o); of=OFFW[g.z.blk]; Z.nrand=0
    for t in g.items():
        if t['st']==2:
            p=[a-b for a,b in zip(t['p'],(of[0],0,of[1]))]; c=min((x for x in Z.it if x.state==2 and x.kind==t['id']),key=lambda x:math.dist(x.pos[:],p),default=None)
            print('  item',[round(x) for x in p],'sim',c is not None and [round(x) for x in c.pos])
            if c is not None and math.dist(c.pos[:],p)<40: c.pos[:]=p
    open('/srv/ga/st/w_%s.wb'%o,'wb').write(bytes(Z))
    if k<len(A):
        e=i-N0; q=list(A[k])
        if e>0:
            if q[6]>=e: q[6]-=e
            else: print('CANNOT EXPRESS',e,q)
        R=(r[0],[tuple(q)]+list(A[k+1:]),bt); pickle.dump(R,open('rest_%s.p'%o,'wb')); _,z=steps(Z,*R[1:]); a=geo2(z); print('rest from here:',round(a[0]),a[3],a[4],'nrand',z.nrand,dsc(z))
    else: open('back_%s'%o,'w').write(str(back-(i-N0))); print('left to the photo',back-(i-N0))
    g.e.close()
