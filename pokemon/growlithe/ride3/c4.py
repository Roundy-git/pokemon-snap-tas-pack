from s3 import *
def one(f):
    n=os.path.basename(f).split('_')[1]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); a=geo2(z); t=time.time()
    for _ in range(200): AL.geo2(C.byref(z))
    t=(time.time()-t)/200*1e6; b=val(z,a[1],a[2]); M=scene(z); e=tuple(z.c.eye); A=[math.atan2(m['pos'][0]-e[0],m['pos'][2]-e[2]) for m in M]; k=min(range(3),key=lambda i:abs(A[i]-b[1])); idx=[k]+[j for j in range(3) if j!=k]; s,m=compose('volcano',z.c.blk,[M[j] for j in idx],e); q=fast(s,e,at_of(e,a[1],a[2]),m); c=dict(zip(idx,zip(q.clr[:3],q.tot[:3])))
    return round(a[0]),q.total,b[0],round(b[1]-a[1],3),round(b[2]-a[2],3),a[3],a[4],[c[j] for j in range(3)],round(t)
if __name__=='__main__':
    F=sorted(glob.glob('pool/*.p'))[:16]
    with mp.Pool(4) as p:
        for r in p.imap(one,F): print(*r)
