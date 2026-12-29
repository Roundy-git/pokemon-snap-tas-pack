from ms import *
# many variants of the single-slide ending per process; raw photos kept, scored later with the real scoring code
ST={'d':'Nd150','g':'Ng150','h':'Nh150','i':'Ni150'}
def one(e,P):
    ap=4142; r=RL(e,ST[P['st']]); sp=Sp(r,ks=('C_Left','C_Right')); sp.n+=P['n0']; sp.gap=P['g0']; S=(5053+P.get('sx',0),20,-550+P.get('sz',0)); r.st()
    while not sp.step(bear(r,S),ap+210):
        if r.t()>4395: return None
    s=r.last; settle(r); tn(r); settle(r); b=r.fire(WB,tmin=s+P.get('d',46),tmax=s+P.get('d',46)+16,tol=.012,O=P.get('OB',(0,0,0)))
    settle(r); [r.st() for _ in range(P.get('w1',0))]; r.c('C_Left'); settle(r); [r.st() for _ in range(P.get('w0',0))]; spin(r,b+P['da']-P['la'],ks=('C_Right','C_Left'),gap=P['sg']); settle(r); r.am=Aim(lim=80,sl=P.get('sl',26),K=P.get('K',900)); a=r.fire(WA,tmin=b+P['da'],tmax=b+P['da']+P.get('dx',14),tol=.012)
    [r.st() for _ in range(P.get('zd',1))]
    if P.get('cp'):
        r.c(P.get('k1','C_Left')); [r.st() for _ in range(P['cp'])]; r.c('C_Right' if P.get('k1','C_Left')=='C_Left' else 'C_Left')
        if P.get('se',1): settle(r)
    am=Aim(sl=P.get('zs',20),lim=80); k=0; tp=b+207+P.get('tp',0)
    while r.t()<tp:
        aa=ang(e); k+=1; x=y=0
        if k>P.get('zk',8): x,y=am.go(wrap(P['Y']-aa[0]),P['Pi']-aa[1],True)
        r.st('Z',x,y)
    n=len(e.log); r.st('Z A'); r.st('Z A'); [r.st('Z') for _ in range(12)]; ph=e.rd(0x800B0598,0x3a0); return ph,list(e.log),(s,b,a),n,r.th
if __name__=='__main__':
    v=sys.argv[1]; LS=[{**dict(w0=0,w1=10,sl=60,K=3000,st='d',g0=17,n0=-9,d=40,dx=9,da=131,la=34,sg=20,sx=0,tp=7,Y=2.7959,Pi=.0254,OB=(12,0,0)),**q} for q in eval(sys.argv[2])]; T0=time.time(); e=Biz('au'+v,secs=72); out=[]; d=0
    while time.time()-T0+d<60:
        t1=time.time(); P=LS.pop(0) if LS else None
        if P is None: break
        try: q=one(e,P)
        except AssertionError: break
        d=max(d,time.time()-t1)
        if q: i=photo_info(q[0]); out.append((P,)+q); print(v,round(i['yaw'],4),round(i['pit'],4),P['st'],[P[k] for k in('g0','n0','da','la','sg','sx','tp','OB')],q[2],[round(z,2) for z in q[4][-1][2:4]],[round(c) for c in i['E']],[(g[0],g[1],[round(c) for c in g[2]],round(g[3],2)) for g in i['g']],flush=True)
        pickle.dump(out,open('/srv/bz/j/a6%s.p'%v,'wb'))
    print(v,len(out),'took',round(d))
