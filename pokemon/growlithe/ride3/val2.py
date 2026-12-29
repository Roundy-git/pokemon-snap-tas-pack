from feed import *; from aim import *; from score import prun
X=pickle.load(open('PH_m6.p','rb')); Q=prun([p[0] for p in X],n=4); w0=wb(open('st/w_m5.wb','rb').read()); w0.nrand=0
for nm,wn in (('second ride from m6','m6g'),('second ride from one throw earlier','m5f')):
    w=wb(open('st/w_%s.wb'%wn,'rb').read()); w.nrand=0
    if wn=='m5f':
        r=pickle.load(open('rest_m5.p','rb')); L,_=steps(w,*r[1:4]); t6=wb(open('st/w_m6.wb','rb').read()).c.t
        while w.c.t<t6: wstep(w,*L.pop(0))
    Z={}; z=cpw(w); 
    for t in range(70): p=cpw(z); wstep(z,0,0,0); f=cpw(z); VL.photo(C.byref(f),C.byref(p)); Z[z.c.t]=f
    D=[];PE=[];YE=[]
    for x,q in zip(X,Q):
        rec=x[0]; e,at,*_=view_of(rec); e=tuple(map(float,e)); G_=mons_of(rec); z=min(Z.values(),key=lambda z:sum(min([abs(v.at-m['time']) for v in z.v if v.an==m['anim']]+[9]) for m in G_))
        v_=[next(v for v in z.v if v.an==m['anim'] and abs(v.at-m['time'])<.3 and math.hypot(v.x-m['pos'][0],v.z-m['pos'][2])<60) for m in G_]
        PE+=[math.hypot(v.x-m['pos'][0],v.z-m['pos'][2]) for v,m in zip(v_,G_)]; YE+=[abs(v.yaw-m['yaw']) for v,m in zip(v_,G_)]
        s,m=compose('volcano',5,[dict(id=58,anim=v.an,time=float(rt(v.an,v.at)),pose=m['pose'],pos=(v.x,v.y,v.z),yaw=v.yaw) for v,m in zip(v_,G_)],e); D.append((q['score'],fast(s,e,at,m).total,z.c.t))
    d=[b-a for a,b,_ in D]; print(nm,len(D),'photos, place error max',round(max(PE),3),'turn max',round(max(YE),4),'score sim-game mean',round(np.mean(d),1),'range',min(d),max(d)); print(sorted(D,reverse=True)[:10])
