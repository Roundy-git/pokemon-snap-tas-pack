from ms import *
# many variants of the single-slide ending per process; raw photos kept, scored later with the real scoring code
ST={'d':'Nd150','g':'Ng150','h':'Nh150','i':'Ni150'}
def one(e,P):
    ap=4142; r=RL(e,ST[P['st']]); sp=Sp(r,ks=('C_Left','C_Right')); sp.n+=P['n0']; sp.gap=P['g0']; S=(5053+P.get('sx',0),20,-550+P.get('sz',0)); r.st()
    while not sp.step(bear(r,S),ap+210):
        if r.t()>4395: return None
    s=r.last; settle(r); tn(r); settle(r); b=r.fire(WB,tmin=s+P.get('d',46),tmax=s+P.get('d',46)+16,tol=.012,O=P.get('OB',(0,0,0)))
    settle(r); r.c('C_Left'); settle(r); spin(r,b+P['da']-P['la'],ks=('C_Right','C_Left'),gap=P['sg']); settle(r); a=r.fire(WA,tmin=b+P['da'],tmax=b+P['da']+14,tol=.012)
    r.st(); am=Aim(sl=10,lim=70); k=0; tp=b+207+P.get('tp',0)
    while r.t()<tp:
        aa=ang(e); k+=1; x=y=0
        if k>10: x,y=am.go(wrap(2.79-aa[0]),.02-aa[1],True)
        r.st('Z',x,y)
    n=len(e.log); r.st('Z A'); r.st('Z A'); [r.st('Z') for _ in range(12)]; ph=e.rd(0x800B0598,0x3a0); return ph,list(e.log),(s,b,a),n,r.th
if __name__=='__main__':
    v=sys.argv[1]; rng=__import__('random').Random(int(sys.argv[2])); T0=time.time(); e=Biz('au'+v,secs=72); out=[]; d=0
    while time.time()-T0+d<60:
        t1=time.time(); g0=rng.choice([17,18,19,20,21]); P=dict(st=rng.choice('dddg'),g0=g0,n0=-3-3*(g0-17)+rng.choice([-2,-1,0,0,1,2]),da=rng.choice([117,118,119,120,121]),la=rng.choice([31,32,33,34,34,35,36]),sg=rng.choice([17,17,18,19]),sx=rng.choice([-6,0,0,6]),tp=rng.choice([0,0,2]),OB=(0,rng.choice([-10,0,0,10]),rng.choice([-15,0,0,15])))
        try: q=one(e,P)
        except AssertionError: break
        d=max(d,time.time()-t1)
        if q: i=photo_info(q[0]); out.append((P,)+q); print(v,P['st'],[P[k] for k in('g0','n0','da','la','sg','sx','tp','OB')],q[2],[round(c) for c in i['E']],[(g[0],g[1],[round(c) for c in g[2]],round(g[3],2)) for g in i['g']],flush=True)
        pickle.dump(out,open('/srv/bz/j/au%s.p'%v,'wb'))
    print(v,len(out),'took',round(d))
