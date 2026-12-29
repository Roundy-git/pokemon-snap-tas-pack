import sys,math,pickle,struct,ctypes as ct,numpy as np
sys.path[:0]=['/tmp/w/emu','/srv/st']
C=ct.CDLL(__import__('os').environ.get('STSO','/srv/st/st.so')); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); bp=ct.POINTER(ct.c_ubyte); ip=ct.POINTER(ct.c_int); d_=ct.c_double
M={}
for i in range(3): M.update(pickle.load(open('/srv/st/mk%d.p'%i,'rb')))
terr=M.pop('terrain'); ID={}; K=[]
for i,((a,t),(m,g)) in enumerate(sorted(M.items())):
    m=m.astype('f4').copy(); c=(np.array(g)&0x400!=0).astype('u1').copy(); K+=[m,c]; C.setm(i,m.ctypes.data_as(fp),len(m)); C.setmc(i,c.ctypes.data_as(bp)); ID[(a,int(t))]=i
C.setk.argtypes=[d_]; C.sete.argtypes=[d_]*2; C.setk(.4); C.sete(0,0)
def setterr(T,g): 
    T=T.astype('f4').copy(); c=(np.array(g)&0x400!=0).astype('u1').copy(); K.append((T,c)); C.sett(T.ctypes.data_as(fp),len(T),c.ctypes.data_as(bp))
NOT=np.zeros((1,3,3),'f4'); NOT[0,:,1]=-90000; setterr(NOT,[0])
C.score.restype=d_; C.score.argtypes=[dp,d_,d_,ct.c_int,ip,dp,ip,ip]
def score(E,yaw,pit,mons):
    """mons: (x,y,z,yaw,anim,t)"""
    E=(d_*3)(*E); n=len(mons); st=(ct.c_int*n)(*[ID[(int(m[4]),int(m[5])%94)] for m in mons]); D=(d_*(4*n))(*[v for m in mons for v in m[:4]]); o=(ct.c_int*(5*n))(); mi=ct.c_int()
    s=C.score(E,yaw,pit,n,st,D,o,ct.byref(mi)); return s,mi.value,np.array(o).reshape(n,5)
