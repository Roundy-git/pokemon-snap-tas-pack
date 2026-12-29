exec(open('/tmp/m/g6.py').read().split("if __name__")[0].replace("'A' if 'A' in sys.argv","'B' if 1"))
def ref(j):
    q,p,s=j; use=sum(1<<i for i in range(4) if q[8+4*i]>=0); L.setlim(1e-6,15.); q=np.array(q)
    for i in range(4):
        if i!=2 and q[8+4*i]>=72: q[8+4*i]=5
    b=(-1e9,)
    for r in range(3): v,x,q2=anneal(2,use,fidx(p-.02),fidx(p+.02),9000,100*s+r,q); b=max(b,(v,r,x,q2),key=lambda z:z[0]); q=b[3]
    return b[2],b[0],p,b[3]
def g4(j):   # Grimer 3 (evolving) with Grimer 4 only
    p,s=j; rn=random.Random(s*991+int(p*1000)); best=(-1e9,None); q=np.zeros(21); q[0]=fidx(p); E=eye(q)
    for n in range(12000):
        x,z=rn.choice(G3)
        if not ing(2,x,z): continue
        d=math.hypot(x-500-E[0],z-4000-E[2])
        if d<250: continue
        a,b=rn.choice(G4); yw=math.atan2(x-500-E[0],z-4000-E[2]); y4=math.atan2(a-500-E[0],b-4000-E[2])
        if abs(wr(yw-y4))>.65: continue
        q=init(p,{2:(x,z,yw+math.pi,4*36+rn.randint(24,33) if rn.random()<.6 else 72+rn.randrange(36)),3:(a,b,0,rn.randrange(72))},2); q[3]+=wr(y4-yw)*rn.random(); q[4]=math.atan2(620+rn.uniform(60,450)-E[1],d); v=score(2,q)[0]
        if v>best[0]: best=(v,q)
    if best[1] is None: return None
    v,x,q=anneal(2,12,fidx(p-.02),fidx(p+.02),9000,s+1,best[1]); return x,v,p,q
if __name__=='__main__':
    t=time.time(); O=sorted(pickle.load(open('/tmp/m/g6.p','rb')),key=lambda o:-o[1])
    J=[(o[3],R[o[2]][0],s) for s,o in enumerate(O[:20])]
    with Pool(4) as P: A=P.map(ref,J,chunksize=1); B=[b for b in P.map(g4,[(1.12+.04*k,s) for k in range(8) for s in range(4)],chunksize=1) if b]
    A.sort(key=lambda o:-o[1]); pickle.dump((A,B),open('g7.p','wb'))
    print([a[0] for a in A])
    for a in A[:6]: show(a[0],2,a[3])
    print('G3+G4'); 
    for b in sorted(B,key=lambda o:-o[1])[:5]: print(b[1]); show(b[0],2,b[3])
    print(time.time()-t)
