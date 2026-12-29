from S import *
import multiprocessing as mp
R=[r for r in pickle.load(open('res4000.p','rb')) if .38<r[1][1]<.55 and r[0]>6000]
def f(k):
    rng=np.random.default_rng(k); y=rng.random(4)*6.28318; out=[]
    C.fixyaw(1,y.ctypes.data)
    for j,(s,v) in enumerate(R[:3]):
        v=v.copy(); out.append(run(k*10+j+1,1.0,v))
    s,v=max(out,key=lambda a:a[0]); return s,y,v
if __name__=='__main__':
    with mp.Pool(4) as p: r=p.map(f,range(72),1)
    r.sort(key=lambda a:-a[0]); pickle.dump(r,open('yw.p','wb'))
    for s,y,v in r[::3]: print(round(s),y.round(2),[round(float(x),3) for x in v[:9]],round(v[11],2),sc(np.r_[v[:9],y[0],v[10:12],y[1],v[13:15],y[2],v[16:18],y[3]])[1][:,3])
