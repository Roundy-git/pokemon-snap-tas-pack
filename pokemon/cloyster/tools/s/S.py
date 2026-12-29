import sys,math,pickle,struct,os,ctypes as ct,numpy as np
sys.path[:0]=['/tmp/w/emu','/tmp/cl','/tmp/cl/s']
os.chdir('/tmp/cl')
from path import PA
C=ct.CDLL('/tmp/cl/s/'+os.environ.get('LIB','sim.so')); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); bp=ct.POINTER(ct.c_ubyte); keep=[]
O=np.array([2000.,0,2500.])
M={}
for i in range(4): M.update(pickle.load(open('/tmp/cl/s/mk%d.p'%i,'rb')))
terr=M.pop('terrain')
for t,(m,g) in M.items(): m=m.copy(); c=(np.array(g)&0x400!=0).astype('u1').copy(); keep+=[m,c]; C.setm(round(t*2),m.ctypes.data_as(fp),len(m)); C.setmc(round(t*2),c.ctypes.data_as(bp))
T=(terr[0]+O.astype('f4')).astype('f4').copy(); TC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); C.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(bp))
for n in('setk','settol'): getattr(C,n).argtypes=[ct.c_double]
C.sete.argtypes=C.setoff.argtypes=[ct.c_double]*2; C.setk(.4); C.sete(0,0)
C.eval2.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,ct.POINTER(ct.c_int),dp,ct.POINTER(ct.c_int),bp]
def P(a): return a.ctypes.data_as(dp)
def ev(E,yaw,pit,mons):
    n=len(mons); D=np.array([m[1:5] for m in mons],'f8'); s=(ct.c_int*n)(*[round(m[0]*2) for m in mons]); o=(ct.c_int*(5*n))(); C.eval2(P(np.array(E,'f8')),yaw,pit,n,s,P(D),o,None); return np.array(o).reshape(n,5)
Q0,Q1=4.0,4.98; qq=np.linspace(Q0,Q1,1961)
def tab(f):
    a=np.array([(c['blk']+c['p'],c['eye'][0],c['eye'][2],c['T'],c['lat']) for _,c,_,_ in pickle.load(open(f,'rb'))]); return a
def itp(a,j):
    _,i=np.unique(a[:,0],return_index=True); a=a[i]; k=np.interp(qq,a[:,0],a[:,j]); m=qq>a[-1,0]; s=(a[-1,j]-a[-40,j])/(a[-1,0]-a[-40,0]); k[m]=a[-1,j]+s*(qq[m]-a[-1,0]); return k
A=tab('rail_RR.p'); B=tab('rail_R2.p'); B=B[B[:,4]>.999]
RT=np.stack([itp(A,1),itp(A,2),itp(B,1),itp(B,2),itp(A,3),qq],1).copy(); C.setrail.argtypes=[dp,ct.c_int,ct.c_double,ct.c_double]; C.setrail(P(RT),len(RT),Q0,Q1)
PP=[np.array([p.at(k) for k in range(520)]).copy() for p in PA]
for i,p in enumerate(PP): C.setpath(i,P(p))
C.setcon.argtypes=C.setlim.argtypes=[ct.c_double]*3; C.setcon(float(np.interp(4.2836,qq,RT[:,4])),119,56); C.setlim(4.3,4.95,1.)
C.anneal.restype=C.score.restype=ct.c_double; C.anneal.argtypes=[ct.c_uint64,ct.c_double,dp,ct.c_void_p]; C.score.argtypes=[dp,ct.POINTER(ct.c_int),ct.POINTER(ct.c_int)]
NV=11
def sc(v):
    o=(ct.c_int*20)(); mi=ct.c_int(); s=C.score(P(np.array(v,'f8')),o,ct.byref(mi)); return s,np.array(o).reshape(4,5),mi.value
def run(a):
    seed,secs,init=a; b=np.zeros(NV); s=C.anneal(seed,secs,P(b),None if init is None else init.ctypes.data); return s,b
def eye(v): i=[np.interp(v[0],qq,RT[:,j]) for j in range(4)]; return np.array([i[0]+(i[2]-i[0])*v[1],v[2],i[1]+(i[3]-i[1])*v[1]])
P0=open('/tmp/cl/ph_3150.bin','rb').read()
def mons(v): return [((.8*v[5+i])%59,*[float(np.interp(v[5+i],range(520),PP[i][:,j])) for j in range(3)],v[8+i]) for i in range(3)]
def photo(v):
    import oracle
    E=eye(v)-O; d=20*np.array([math.cos(v[4])*math.sin(v[3]),math.sin(v[4]),math.cos(v[4])*math.cos(v[3])]); p=oracle.setf(P0,8,*E,*(E+d)); r=mons(v); mi=sc(v)[2]; r=[r[mi]]+[r[i] for i in range(3) if i!=mi]
    for i in range(12):
        b=struct.pack('>I5f',0x02d82000,round(r[i][0]*2)/2,r[i][1]-2000,r[i][2],r[i][3]-2500,r[i][4]%6.28318) if i<3 else struct.pack('>I5f',0xfff80000,0,0,0,0,0); p=p[:0x20+24*i]+b+p[0x38+24*i:]
    return p
if __name__=='__main__':
    if sys.argv[1]=='chk':
        import oracle
        b=struct.unpack('>6f',P0[8:32]); d=np.array(b[3:])-b[:3]; Q=[oracle.getpk(P0,i) for i in(0,3,4)]
        print(ev(np.array(b[:3])+O,math.atan2(d[0],d[2]),math.asin(d[1]/np.linalg.norm(d)),[(q[0],q[1]+2000,q[2],q[3]+2500,q[4]) for q in Q]))
        h=math.degrees(math.atan2(-d[0],-d[2])); print('yaw rel',[(math.degrees(q[4])-h)%360 for q in Q])
    else:
        import multiprocessing as mp,oracle
        n,secs,s0=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3])
        with mp.Pool(4) as p: R=p.map(run,[(s0+i,secs,None) for i in range(n)],1)
        R=[r for r in R if r[0]>0]; R.sort(key=lambda a:-a[0]); pickle.dump(R,open('s/res%d.p'%s0,'wb')); print([round(r[0]) for r in R])
        for (s,v),r in zip(R[:8],oracle.prun([photo(v) for _,v in R[:8]])): _,o,mi=sc(v); print(round(s),'game',r['score'],r['same'],r['clr'][:3],r['tot'][:3],[round(float(x),2) for x in v],mi,eye(v).round())
