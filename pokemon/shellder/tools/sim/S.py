import sys,math,pickle,struct,os,ctypes as ct,numpy as np
sys.path[:0]=['/srv/bz/score','/tmp/sh/s']; os.chdir('/tmp/sh/s')
C=ct.CDLL(os.environ.get('LIB','./sim.so')); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); bp=ct.POINTER(ct.c_ubyte); keep=[]
def P(a): return a.ctypes.data_as(dp)
GRP=int(os.environ.get('GRP','1')); O=np.array([6000.,0,-3500.] if GRP==1 else [2000.,0,2500.]); M={}
for i in range(4): M.update(pickle.load(open('mk%d.p'%i,'rb')))
terr=M.pop('terrain')
sid=lambda a,t:int(t) if a==0 else 100*a+int(round(t*2))
for (a,t),(m,g) in M.items(): m=m.copy(); c=(np.array(g)&0x400!=0).astype('u1').copy(); keep+=[m,c]; C.setm(sid(a,t),m.ctypes.data_as(fp),len(m)); C.setmc(sid(a,t),c.ctypes.data_as(bp))
if GRP==2: terr=pickle.load(open('tk0.p','rb'))['terrain']
T_=(terr[0]+O.astype('f4')).astype('f4'); near=((T_[...,0].min(1)<5600)&(T_[...,0].max(1)>2200)&(T_[...,2].min(1)<4200)&(T_[...,2].max(1)>1500)) if GRP==2 else ((T_[...,0].min(1)<5700)&(T_[...,0].max(1)>4100)&(T_[...,2].min(1)<-1200)&(T_[...,2].max(1)>-4100)); T_=T_[near].copy(); TC=(np.array(terr[1])&0x400!=0).astype('u1')[near].copy(); C.sett(T_.ctypes.data_as(fp),len(T_),TC.ctypes.data_as(bp))
if os.environ.get('NOTERR'): pass
for n in('setk','settol'): getattr(C,n).argtypes=[ct.c_double]
C.sete.argtypes=[ct.c_double]*2; C.setk(.4); C.sete(0,0)
q0,dq,RL=pickle.load(open('rail.p' if GRP==1 else 'rail4.p','rb')); C.setrail.argtypes=[dp,ct.c_int,ct.c_double,ct.c_double]; RL=RL.copy(); C.setrail(P(RL),len(RL),q0,dq)
PP=pickle.load(open('paths.p' if GRP==1 else 'paths4.p','rb')); C.setpath.argtypes=[ct.c_int,dp,ct.c_int]
for i,p in enumerate(PP): p=p.copy(); keep.append(p); C.setpath(i,P(p),len(p))
SPT=np.array([[4840,0,-3473],[4553,0,-3205],[4678,0,-3444],[4919,0,-2884]],'f8'); 
if GRP==2: SPT=np.array([[2742.1,-197,2065.5],[2985,-200,2507],[3587.8,-193,2688.8],[0,0,0]],'f8')
C.setg.argtypes=[ct.c_double]*3+[ct.c_int]*2
if GRP==2: C.setg(math.pi/90,4.02,4.98,1,3)
C.setspot.argtypes=[dp]; C.setspot(P(SPT))
B6=np.array({'1':[4778.,0,-3834.,5.7337],'2':[5480.,0,-1544.,4.042],'3':[5498.,0,-2003.,4.3]}[os.environ.get('SP','1')]); C.set603.argtypes=[dp]; C.set603(P(B6))
NV=24; FR=int(os.environ.get('FR','0')); C.setfree(FR); C.setht(int(os.environ.get('HT','0'))); C.setfm(int(os.environ.get('FM','-1'))); pi=math.pi
LB=np.array([0,-pi,-pi,0,0,20,-9,-.39,0,0,0,-pi,0,0,0,0,0,0,-pi,0,0,0,0,0],'f8'); UB=np.array([1,pi,pi,150,0,300,9,.785,6.283,78.99,46,pi,59.9,59.9,59.9,59.9,100,250,pi,206,206,206,206,float(os.environ.get('BACK','0'))],'f8')
if GRP==2: UB[3]=UB[16]=300; UB[5]=480; LB[5]=200
C.setopt.argtypes=[ct.c_int,ct.c_int,dp,dp]
def opt(u6,hm=0,off=0):
    global _u; _u=UB.copy(); _u[4]=off; C.setopt(u6,hm,P(LB),P(_u))
C.anneal.restype=C.score.restype=ct.c_double; C.anneal.argtypes=[ct.c_uint64,ct.c_double,dp,ct.c_void_p]
ip=ct.POINTER(ct.c_int); C.score.argtypes=[dp,ip,ip,dp,ip,ip,ip,dp,dp,dp]
def sc(v):
    o=(ct.c_int*30)(); mi=ct.c_int(); pa=np.zeros(6); ids=(ct.c_int*6)(); n=ct.c_int(); kk=(ct.c_int*4)(); ql=np.zeros(2); E=np.zeros(3); D=np.zeros(24)
    s=C.score(P(np.array(v,'f8')),o,ct.byref(mi),P(pa),ids,ct.byref(n),kk,P(ql),P(E),P(D)); n=n.value
    return dict(s=s,o=np.array(o).reshape(6,5)[:n],mi=mi.value,parts=pa[:n],ids=list(ids)[:n],k=list(kk),q=ql[0],l=ql[1],E=E,D=D.reshape(6,4)[:n],at=None)
def run(a):
    cfg,seed,secs,init=a; opt(*cfg); b=np.zeros(NV); s=C.anneal(seed,secs,P(b),None if init is None else init.ctypes.data); return cfg,s,b
PH0=open('/tmp/sh/ph1.bin' if GRP==1 else '/tmp/sh/ph4.bin','rb').read()
setf=lambda p,o,*v: p[:o]+struct.pack('>%df'%len(v),*v)+p[o+4*len(v):]
def st_of(v,i,kk,T): pass
C.ride2=None
def photo(v,r=None):
    r=r or sc(v); E=r['E']-O; d=20*np.array([math.cos(v[7])*math.sin(v[6]),math.sin(v[7]),math.cos(v[7])*math.cos(v[6])]); p=setf(PH0,8,*E,*(E+d)); L=[r['mi']]+[i for i in range(len(r['ids'])) if i!=r['mi']] if r['mi']>=0 else list(range(len(r['ids'])))
    for n in range(12):
        if n<len(L):
            i=L[n]; x,y,z,yw=r['D'][i]
            if r['ids'][i]==4: t=v[10]; w,at=(603<<19|87,round(t*2)/2) if t<=35 else (603<<19|1<<13|88,min(11,round((t-35)*2)/2))
            else: w,at=90<<19,(anim(v) if GRP==1 else float(r['k'][r['ids'][i]]%79))
            b=struct.pack('>I5f',w,at,x-O[0],y,z-O[2],yw%6.28318)
        else: b=struct.pack('>I5f',0xfff80000,0,0,0,0,0)
        p=p[:0x20+24*n]+b+p[0x38+24*n:]
    return p
_st=(ct.c_int*6)()
def anim(v):
    E=np.zeros(3);D=np.zeros(24);ids=(ct.c_int*6)();q=ct.c_double();l=ct.c_double();kk=(ct.c_int*4)(); C.geo(P(np.array(v,'f8')),P(E),P(D),_st,ids,ct.byref(q),ct.byref(l),kk); return float(_st[0])
if __name__=='__main__':
    import multiprocessing as mp; from score import prun
    n,secs,tag=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; cf=eval(sys.argv[4]); J=[(c,s*7+hash(tag)%1000,secs,None) for c in cf for s in range(1,n+1)]
    with mp.Pool(4) as p: X=p.map(run,J,1)
    pickle.dump(X,open('R_%s.p'%tag,'wb')); B=[]
    for c in cf:
        r=sorted([x for x in X if x[0]==c],key=lambda a:-a[1]); print(c,[round(x[1]) for x in r]); opt(*c); B+=[(c,x[2],sc(x[2])) for x in r[:4]]
    F=[]
    for c,v,r in B: opt(*c); F.append(photo(v,r))
    for (c,v,r),g in zip(B,prun(F,n=1)): print(c[:2],round(r['s']),'game',g['score'],g['same'],g['clr'][:5],'main',r['ids'][r['mi']] if r['mi']>=0 else None,'ids',r['ids'],'parts',r['parts'].round().astype(int),'k',r['k'],'q %.3f l %.2f'%(r['q'],r['l']),'E',r['E'].round(),v.round(2).tolist()[:12])
