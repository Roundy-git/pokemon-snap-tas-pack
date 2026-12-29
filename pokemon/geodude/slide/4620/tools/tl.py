from ms import *
# many variants of the single-slide ending per process; raw photos kept, scored later with the real scoring code
ST={'d':'Nd150','g':'Ng150','h':'Nh150','i':'Ni150'}
def one(e,P):
    ap=4142; r=RL(e,ST[P['st']]); sp=Sp(r,ks=('C_Left','C_Right')); sp.n+=P['n0']; sp.gap=P['g0']; S=(5053+P.get('sx',0),20,-550+P.get('sz',0)); r.st()
    while not sp.step(bear(r,S),ap+P.get('ts',210)):
        if r.t()>4395: return None
    s=r.last; settle(r); tn(r); settle(r); b=r.fire(WB,tmin=s+P.get('d',46),tmax=s+P.get('d',46)+P.get('dx',16),tol=.012,O=P.get('OB',(0,0,0)))
    settle(r); r.c('C_Left'); settle(r); spin(r,b+P['da']-P['la'],ks=('C_Right','C_Left'),gap=P['sg']); settle(r); r.am=Aim(lim=80,sl=16,K=320); a=r.fire(WA,tmin=b+P['da'],tmax=b+P['da']+14,tol=.012)
    r.st(); am=Aim(sl=10,lim=70); k=0; tp=b+207+P.get('tp',0)
    O2=[]
    for dt in (-14,-10,-7,-4,-2,0,2,4,7,10,14):
        while r.t()<tp+dt:
            aa=ang(e); k+=1; x=y=0
            if k>10: x,y=am.go(wrap(2.79-aa[0]),.0-aa[1],True)
            r.st('Z',x,y)
        e.save('/srv/bz/w/T%s.State'%sys.argv[1]); c=dict(e.c); r.st('Z A'); r.st('Z A'); [r.st('Z') for _ in range(10)]; O2.append((dt,e.rd(0x800B0598,0x3a0))); e.load('/srv/bz/w/T%s.State'%sys.argv[1]); e.c={}
    return O2,(s,b,a)
if __name__=='__main__':
    v=sys.argv[1]; T0=time.time(); e=Biz('tl'+v,secs=78); out=[]; d=0
    for name,kw in eval(sys.argv[2]):
        t1=time.time()
        if t1-T0+d>72: print(v,'skipped',name); continue
        P=dict(st='d',g0=17,n0=-3,da=118,la=31,sg=18); P.update(kw)
        if 'da' in kw: P['la']=31
        q=one(e,P); d=max(d,time.time()-t1)
        if not q: print(v,name,'no throw'); continue
        out.append((name,)+q); i=photo_info(dict(q[0])[0]); print(v,name,q[1],[round(c) for c in i['E']],[(g[0],g[1],[round(c) for c in g[2]],round(g[3],2)) for g in i['g']],flush=True); pickle.dump(out,open('/srv/bz/j/tl%s.p'%v,'wb'))
    print(v,'per trial',round(d))
