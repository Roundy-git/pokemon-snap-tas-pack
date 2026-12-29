import sys; sys.argv.append('A') if 0 else None
exec(open('/tmp/m/gc2.py').read().split("if __name__=='__main__'")[0].replace('libgms3.so','libgmsv.so'))
ZS=np.array(g['zs']); XS=np.array(g['xs'])
def one(i,p,dy,x,z,an,off=(0,0),yw=0):
    q=init(p,{i:(x,z,yw,an)},i); q[2]=dy; E=eye(q); q[3]=math.atan2(x-500-E[0],z-4000-E[2]); return score(i,q)[2][i],E
G3=[(int(xs),int(zs)) for xs in range(-900,-79,40) for zs in range(2840,3881,40)]
def ing(i,x,z): iz=int(round((z-ZS[0])/10)); ix=int(round((x-XS[0])/10)); return 0<=iz<r.shape[1] and 0<=ix<r.shape[2] and r[i][iz,ix]
GP=[[(x,z) for x in range(640,2800,60) for z in (range(-1140,740,60) if i==0 else range(1140,1900,40)) if ing(i,x,z)] for i in(0,1)]
def job(p):
    out=[]
    for dy in(-20,20):
        V=[]
        for i in(0,1):
            best=[]
            for x,z in GP[i]:
                w,E=one(i,p,dy,x,z,14)
                if w[3]>=4: best.append((w[3]/max(1,w[2]),w[3],x,z,math.atan2(x-500-E[0],z-4000-E[2])))
            V.append(best)
        M=[]
        for x,z in G3:
            if not ing(2,x,z): continue
            w,E=one(2,p,dy,x,z,36*2+20)
            if w[3]>=740 and w[3]>.97*w[2]: M.append((w[3],x,z,math.atan2(x-500-E[0],z-4000-E[2])))
        # angular gap between a big G3 and a visible back Grimer
        def gap(a,b): return abs((a-b+math.pi)%(2*math.pi)-math.pi)
        r0=[]
        for i in(0,1): r0.append(min([(gap(m[3],v[4]),m[1:3],v[2:4],v[1]) for m in M for v in V[i] if v[0]>.8],default=None))
        out.append((p,dy,[len(v) for v in V],[max([v[1] for v in b if v[0]>.8],default=0) for b in V],len(M),r0,V,M))
    return out
if __name__=='__main__':
    t=time.time(); P=[round(1.02+.02*k,3) for k in range(36)]
    with Pool(4) as o: R=[y for x in o.map(job,P,chunksize=1) for y in x]
    pickle.dump(R,open('gc3.p','wb'))
    for y in R: print(y[0],y[1],'vis',y[2],'maxpx',y[3],'bigG3',y[4],'gap', [None if k is None else (round(math.degrees(k[0]),1),k[1],k[2],int(k[3])) for k in y[5]])
    print(time.time()-t)
