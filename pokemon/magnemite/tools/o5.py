# photo search over simulated lure outcomes: q = p, aim, step k
from sim import *
def cand(DT=40):
    R=[r for r in pickle.load(open('sim.p','rb')) if r[0]<=DT]; out=[]
    for r in R:
        l,ld,J,ar=run((r[2],r[3])); out.append((r,l,ld,J,ar))
    return out
def layout(c,k,tm=.7,pose='hit'):
    r,l,ld,J,ar=c; s=l[k]; x,z,y,a,t,stt=s[ld]; g=gnd(x,z)
    if g is None: return None
    if pose!='hit': pose,tm=a,t%60
    M=[(pose,tm,x,g,z,y)]
    for i in(1,2,3):
        if i==ld: continue
        X,Z,Y,a,t,stt=s[i]; G=gnd(X,Z)
        if G is None: return None
        if stt=='up': M.append((pose,tm,X,g+115,Z,y))
        else: M.append((a,t%60,X,G,Z,Y))
    return M
def ev5(c,q,pose='hit',DM=215):
    k0=max(c[3].values()); k=int(k0+q[3]*(len(c[1])-1-k0)); M=layout(c,k,pose=pose)
    if M is None: return -1,None
    p=.24+q[0]*.32; E=eyeat(p); dx,dz=M[0][2]-E[0],M[0][4]-E[2]; D=math.sqrt(dx*dx+dz*dz+(M[0][3]-E[1]+100)**2)
    if D<DM: return D-DM,None
    if D>420: return 420-D,None
    yaw=math.atan2(dx,dz)+(q[1]-.5)*.6; h=math.hypot(dx,dz); pit=math.atan2(E[1]-M[0][3]-60,h)+(q[2]-.5)*.6
    if pit>.785 or pit<-.39: return -500,None
    a=(tuple(E),yaw,pit,M); return score(*a,want=0)[1],(a,k,p,D)
if __name__=='__main__':
    terrain(False); w=int(sys.argv[1]); pose=sys.argv[2]; DM=float(sys.argv[3]); C=cand()[w::3]; rng=np.random.default_rng(w); B=[]; t0=time.time(); n=0
    secs=float(sys.argv[4])
    best={}
    # rank candidates by quick random+anneal, then polish
    for rd in range(2):
        L_=C if rd==0 else [C[i] for i in sorted(best,key=lambda i:-best[i][0])[:12]]
        ix=range(len(C)) if rd==0 else sorted(best,key=lambda i:-best[i][0])[:12]
        for i in ix:
            tl=secs*.5/len(ix); t1=time.time()
            while time.time()-t1<tl:
                Q=rng.random((80,4)); s=[ev5(C[i],q,pose,DM)[0] for q in Q]; j=int(np.argmax(s)); q,v=Q[j],s[j]
                for it in range(300):
                    c=np.clip(q+rng.normal(size=4)*(.2*.985**it+.003)*(rng.random(4)<.5),0,1); u=ev5(C[i],c,pose,DM)[0]
                    if u>=v or rng.random()<math.exp((u-v)/(30*.98**it+.01)): q,v=c,u
                    if i not in best or v>best[i][0]: best[i]=(v,q.copy())
    out=[]
    for i in sorted(best,key=lambda i:-best[i][0]):
        v,q=best[i]
        if v<1000: continue
        a,k,p,D=ev5(C[i],q,pose,DM)[1]; terrain(True); s=score(*a); terrain(False); out.append((s[0],int(v),C[i][0],k,round(p,3),round(D),a,s[2].tolist()))
    pickle.dump(out,open('o5_%s_%d.p'%(pose,w),'wb'))
    for o in out[:6]: print(o[0],o[1],o[2],'k',o[3],'p',o[4],'D',o[5],'yaw %.2f pit %.2f'%o[6][1:3],[(m[0],round(m[1]),[round(x) for x in m[2:5]],round(m[5],1)) for m in o[6][3]],[r[3] for r in o[7]])
