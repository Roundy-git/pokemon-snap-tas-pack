import sys,os;os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
R=pickle.load(open('R_l2.p','rb')); opt(0,7,0)
for r in R[:2]:
    a=np.tile(r[4]['k'],(30,1)).astype('f8'); nb=np.zeros((30,24),'i4'); C.setpool(P(a),nb.ctypes.data_as(ipp),30,24)
    def f(v):
        PA[:1]=0; o=(ct.c_int*30)(); mi=ct.c_int(); pa=np.zeros(6); ids=(ct.c_int*6)(); n=ct.c_int(); E=np.zeros(3); D=np.zeros(24); return round(C.scorep(0,P(v),o,ct.byref(mi),P(pa),ids,ct.byref(n),P(E),P(D)))
    v0=r[2]; print(r[1],f(v0),v0.round(2).tolist())
    # free the view a little for each h: small local re-aim
    def g(v,m=250):
        rng=np.random.default_rng(1); b=v.copy(); s=f(b)
        for i in range(m):
            w=b.copy(); w[6]+=.03*rng.normal(); w[7]+=.03*rng.normal(); t=f(w)
            if t>=s: b,s=w,t
        return s
    for i,nm in ((12,'S1'),(13,'S2'),(14,'S3')):
        print(nm,[(h,g(np.where(np.arange(NV)==i,h+.2,v0),60)) for h in range(0,60,4)])
    print('anim',[(h,g(np.where(np.arange(NV)==9,h+.2,v0),60)) for h in range(0,79,10)]); print('bob',[(h,g(np.where(np.arange(NV)==8,h,v0),60)) for h in range(0,7)])
