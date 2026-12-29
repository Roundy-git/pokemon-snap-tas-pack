import ctypes as ct,pickle,numpy as np,math,sys,json,struct
sys.path[:0]=['/tmp/w/emu','/tmp/z']
L=ct.CDLL('/tmp/z/libzb.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ub=ct.POINTER(ct.c_ubyte); keep=[]
D=pickle.load(open('/tmp/z/zk4_0.p','rb')); TR=D.pop('terrain')
for t in range(32): m=D[(0,2.*t)].astype('f4').copy(); keep.append(m); L.setm(t,m.ctypes.data_as(fp),len(m))
T=TR[0].astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0)
R=pickle.load(open('/tmp/z/ride.p','rb')); OFF=np.array([-1000,0,-6000.])
def tab():
    P=[{},{},{}]; rail=[]
    for x in R:
        o=OFF if x[3]==3 else 0*OFF
        if x[3] in(3,4) and (x[3]==4 or x[4]>.93):
            c=np.array(x[5])+o
            if not rail or c[2]>rail[-1][3]+.05: rail.append([x[3]+x[4],*c])
        for z in x[7]:
            if z['fl'] or z['beh'] not in(4,5): continue
            i=0 if z['beh']==5 else (1 if z['u']==2149598272+0 or False else None)
            if i is None: i=1 if key[z['u']]=='HR' else 2
            P[i][x[1]]=[z['x']+o[0],z['y'],z['z']+o[2],z['yaw']]
    out=[]
    for p in P:
        t=np.array(sorted(p)); v=np.array([p[k] for k in t]); v[:,3]=np.unwrap(v[:,3]); g=np.arange(t[0],t[-1]+1); out.append(np.stack([np.interp(g,t,v[:,j]) for j in range(4)],1))
    return out,np.array(rail)
key={}
for x in R:
    for z in x[7]:
        if z['beh']==4 and not z['fl'] and z['u'] not in key: key[z['u']]='HR' if z['y']>2000 else 'LOW'
PA,RAIL=tab(); 
for i,p in enumerate(PA): q=p.copy(); keep.append(q); L.setpath(i,q.ctypes.data_as(dp),len(q))
_r=RAIL[:,1:].copy(); keep.append(_r); L.setrail(_r.ctypes.data_as(dp),len(_r))
for f,n in(('setlim',2),('setgap',2),('setdip',1),('setrate',1),('setmask',3),('setzoff',1),('setfix',2)): getattr(L,f).argtypes=[ct.c_double]*n
L.score.restype=ct.c_double; L.score.argtypes=[ct.c_int,dp,ct.POINTER(ct.c_int),dp]; L.anneal.restype=ct.c_double
L.anneal.argtypes=[ct.c_int,dp,ct.c_int,ct.c_ulonglong,ct.c_int,dp]; L.eye.argtypes=[dp,dp]
def score(a,q): q=np.array(q,'f8'); w=(ct.c_int*15)(); x=(ct.c_double*1)(); v=L.score(a,q.ctypes.data_as(dp),w,x); return v,x[0],np.array(w).reshape(3,5)
def anneal(a,it=6000,seed=1,q0=None): q=np.zeros(11) if q0 is None else np.array(q0,'f8'); x=(ct.c_double*1)(); v=L.anneal(a,q.ctypes.data_as(dp),it,seed,0 if q0 is None else 1,x); return v,x[0],q
def eye(q): q=np.array(q,'f8'); E=np.zeros(3); L.eye(q.ctypes.data_as(dp),E.ctypes.data_as(dp)); return E
def zpos(i,a): k=int(a); f=a-k; return PA[i][k]*(1-f)+PA[i][k+1]*f
def photo(a,q,P0=None,bl=4):
    from oracle import sv,setf
    p=bytearray(sv[0xabe0:0xabe0+0x3a0]); p[1]=(p[1]&0xe0)|bl; p=bytes(p); E=eye(q); y,t=q[5],q[6]
    p=setf(p,8,*E,E[0]+20*math.cos(t)*math.sin(y),E[1]+20*math.sin(t),E[2]+20*math.cos(t)*math.cos(y)); l=[a]+[i for i in range(3) if i!=a]
    for j in range(12):
        if j<3: i=l[j]; z=zpos(i,q[i]); r=struct.pack('>I5f',(41<<19),2.*(int(math.floor(q[7]))%32),z[0],z[1]-q[8+i],z[2],z[3]%(2*math.pi))
        else: r=b'\0'*24
        p=p[:0x20+24*j]+r+p[0x38+24*j:]
    return p
