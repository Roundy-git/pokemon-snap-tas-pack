exec(open('/tmp/m/g7.py').read().split('\nif __name__')[0])
def g4h(j):
    p,s=j; rn=random.Random(s*991+int(p*1000)); C=[]; q=np.zeros(21); q[0]=fidx(p); E=eye(q); TIP=[(x,z) for x in range(-400,-79,10) for z in range(2900,3200,10) if ing(2,x,z)]; F4=[(x,z) for x in range(1130,1541,20) for z in range(3340,3500,20) if ing(3,x,z)]
    for n in range(12000):
        x,z=rn.choice(TIP); d=math.hypot(x-500-E[0],z-4000-E[2]); a,b=rn.choice(F4); yw=math.atan2(x-500-E[0],z-4000-E[2]); y4=math.atan2(a-500-E[0],b-4000-E[2])
        q=init(p,{2:(x,z,rn.random()*6.28,72+rn.randrange(36)),3:(a,b,0,rn.randrange(72))},2); q[3]+=wr(y4-yw)*rn.random(); q[4]=math.atan2(620+rn.uniform(60,235)-E[1],d); C.append((score(2,q)[0],n,q))
    C.sort(key=lambda c:-c[0]); b=(-1e9,)
    for c in C[:3]:
        v,x,q=anneal(2,12,fidx(p-.02),fidx(p+.02),7000,s+1,c[2]); b=max(b,(v,x,p,q),key=lambda z:z[0])
    return b
if __name__=='__main__':
    t=time.time(); L.setlim(1e-6,15.)
    with Pool(4) as P: B=P.map(g4h,[(1.22+.02*k,s) for k in range(7) for s in range(4)],chunksize=1)
    pickle.dump(B,open('g8.p','wb'))
    for b in sorted(B,key=lambda o:-o[0])[:4]: print(b[0]); show(b[1],2,b[3])
    print(time.time()-t)
