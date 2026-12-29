import sys,math,pickle,struct,ctypes as ct,numpy as np,time
sys.path[:0]=['/srv/bb/s','/tmp/w/emu']
H='/srv/bb/'; C=ct.CDLL(H+'s/sb.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); bp=ct.POINTER(ct.c_ubyte); d_=ct.c_double
M={}
for i in range(4): M.update(pickle.load(open(H+'s/mk%d.p'%i,'rb')))
terr=M.pop('terrain'); O=np.array([3000.,0,-5000.]); K=[]; ID={}
NM=['idle','idle320','idle50','walk','run','pest','hit','lie','getup','EAT']
CEN=np.zeros((1024,3))
for i,((a,t),(m,g)) in enumerate(sorted(M.items())):
    m=m.astype('f4').copy(); c=(np.array(g)&0x400!=0).astype('u1').copy(); K+=[m,c]; C.setm(i,m.ctypes.data_as(fp),len(m)); C.setmc(i,c.ctypes.data_as(bp)); C.setid(a,int(t),i); ID[(a,int(t))]=i
ROOT_=pickle.load(open(H+'root.p','rb'))
for (a,t),i in ID.items():
    if a in(6,9):
        k=[x for x in ROOT_ if x[0]==a and abs(x[1]-t)<=1.01]
        if k: CEN[i]=np.array(ROOT_[min(k,key=lambda x:abs(x[1]-t))][:3])*.1
C.setcen(CEN.ctypes.data_as(dp),1024)
import os
C.setd3(int(os.environ.get('D3',0)))
C.setk.argtypes=[d_]; C.sete.argtypes=[d_]*2; C.setk(.4); C.sete(0,0)
T=(terr[0]+O.astype('f4')).astype('f4'); TCw=(np.array(terr[1])&0x400!=0).astype('u1'); C.setterr(T.ctypes.data_as(fp),len(T),TCw.ctypes.data_as(bp))
RB=ct.create_string_buffer(open('/srv/bz/w/bbram.bin','rb').read(),0x800000); C.init(RB)
def tb(f):
    a=np.array([(b+p,E[0],E[2]) for b,p,E,_,_,_ in pickle.load(open(H+f,'rb'))]); _,i=np.unique(a[:,0],return_index=True); return a[i]
QM=2.9; q=np.linspace(0,QM,2901); r0,r1=tb('rail0.p'),tb('rail10.p')
RT=np.stack([q]+[np.interp(q,r[:,0],r[:,k]) for r in(r0,r1) for k in(1,2)],1).copy(); C.setrail.argtypes=[dp,ct.c_int,d_]; C.setrail(RT.ctypes.data_as(dp),len(q),QM)
C.anneal.restype=C.score.restype=d_; C.anneal.argtypes=[ct.c_uint64,d_,dp,ct.c_void_p,d_]; C.score.argtypes=[dp,ct.POINTER(ct.c_int),ct.c_int]
C.setcfg.argtypes=[d_,d_,ct.c_int,ct.c_int,d_,d_]; C.setq.argtypes=[d_]*4; C.railp.argtypes=[d_,d_,dp]; C.gg.argtypes=[d_,d_,dp]; C.setap.argtypes=[ct.c_int,d_,d_]; C.yaws.argtypes=[dp,dp]
def fx(v):
    o=(d_*3)(); v=np.array(v,'f8'); C.yaws(v.ctypes.data_as(dp),o); v[[7,12,17]]=list(o); return v
def rail(q,l): o=(d_*2)(); C.railp(q,l,o); return o[0],o[1]
def gnd(x,z): o=(d_*4)(); t=C.gg(x,z,o); return t,o[0]
def run(seed,secs,init=None,TH=150.):
    b=np.zeros(22); s=C.anneal(seed,secs,b.ctypes.data_as(dp),None if init is None else init.ctypes.data,TH); return s,b
def sc(v): o=(ct.c_int*20)(); v=np.array(v,'f8'); s=C.score(v.ctypes.data_as(dp),o,0); return s,np.array(o)[:15].reshape(3,5)
def show(s,v):
    x,z=rail(v[0],v[1]); print(round(s),'q%.3f lat%.2f y%.0f yaw%.2f pit%.2f'%tuple(v[:5]),' | '.join('%s@%.0f (%.0f,%.0f) y%.2f d%.0f'%(NM[int(v[8+5*j])],v[9+5*j],v[5+5*j],v[6+5*j],v[7+5*j]%6.283,math.hypot(v[5+5*j]-x,v[6+5*j]-z)) for j in range(3)),'clr',sc(v)[1][:,3].tolist(),'px',sc(v)[1][:,2].tolist())
P0=open(H+'p5690.bin','rb').read()[:0x3a0]; W0={a:1<<19|a<<13|{6:96,7:97,8:98,9:99}.get(a,0) for a in range(10)}
def photo(v):
    import oracle
    x,z=rail(v[0],v[1]); E=np.array([x,v[2],z])-O; d=20*np.array([math.cos(v[4])*math.sin(v[3]),math.sin(v[4]),math.cos(v[4])*math.cos(v[3])]); p=oracle.setf(P0,8,*E,*(E+d))
    for i in range(12):
        if i<3: w=v[5+5*i:]; t=round(w[4]); a=int(w[3]); t=t&~1 if a==1 else t; b=struct.pack('>I5f',W0[a],t,w[0]-O[0],gnd(w[0],w[1])[1],w[1]-O[2],w[2]%6.283185)
        else: b=struct.pack('>I5f',0xfff80000,0,0,0,0,0)
        p=p[:0x20+24*i]+b+p[0x38+24*i:]
    return p
if __name__=='__main__':
    import multiprocessing as mp
    n,secs,t0,sep,cam,am,mm=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6],0),int(sys.argv[7],0)
    C.setcfg(sep,cam,am,mm,0,176)
    if len(sys.argv)>8: C.setq(*eval(sys.argv[8]))
    if len(sys.argv)>9: C.setap(*eval(sys.argv[9]))
    with mp.Pool(4) as p: r=p.starmap(run,[(t0+i,secs) for i in range(n)],1)
    r=[(s,fx(v)) for s,v in r if s>0]; r.sort(key=lambda a:-a[0]); pickle.dump(r,open(H+'s/res%d.p'%t0,'wb'))
    for s,v in r[:8]: show(s,v)
    print([round(a) for a,_ in r])
    import oracle
    for (s,v),x in zip(r[:6],oracle.prun([photo(v) for _,v in r[:6]])): print(round(s),x['score'],x['same'],x['clr'][:3],x['tot'][:3])
