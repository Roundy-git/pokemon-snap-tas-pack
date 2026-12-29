import jo; from jo import *
def ev2(v): return jo.ev(v,3,3)
jo_round=None
def run2(a):
    seed,secs=a; g=np.random.default_rng(seed); out=[]; t0=time.time()
    S=[r[1] for f in('jo_33.p',) for r in pickle.load(open('/srv/jp/'+f,'rb'))]
    sg=np.array([1.5,5,1.5,4,1.5,4,.006,.1,.01,.01])
    while time.time()-t0<secs:
        v=S[g.integers(len(S))].copy(); 
        for i,L in((0,[49,50,153,154,20,22,24]),(2,[7,8,9,10,42,43,44,46]),(4,[5,6,7,8,42,43,44])):
            if g.random()<.5: v[i]=g.choice(L)
        c=ev2(v); b=(c,v); 
        for n in range(700):
            T=8*(1-n/700)+.3; w=v.copy(); k=g.random(10)<.25; k[g.integers(10)]=True
            w+=k*g.normal(size=10)*sg*g.choice([.15,.5,1.5]); w[6]=np.clip(w[6],.36,.48); w[7]=np.clip(w[7],0,1); w[0]%=160; w[2]%=120; w[4]%=120
            d=ev2(w)
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/T): v,c=w,d
            if (d[1],d[0])>(b[0][1],b[0][0]): b=(d,w)
        out.append(b); pickle.dump(out,open('/srv/jp/j2_%d.p'%seed,'wb'))
    return out
if __name__=='__main__':
    with Pool(4) as p: p.map(run2,[(i,int(sys.argv[1])) for i in range(4)])
