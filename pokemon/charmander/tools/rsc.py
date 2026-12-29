import ctypes as ct,pickle,numpy as np,math,sys
L=ct.CDLL('/tmp/r/librsc.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ub=ct.POINTER(ct.c_ubyte); keep=[]
def d_(a): a=np.ascontiguousarray(a,'f8'); keep.append(a); return a.ctypes.data_as(dp)
NM=6; O4=np.array([-7000.,0,1000.]); O5=np.array([-10000.,0,3000.]); D={}
for k in range(4): D.update(pickle.load(open('/tmp/r/mk4_%d.p'%k,'rb')))
TR=D.pop('terrain'); KEY=sorted(D); A0=[next(i for i,k in enumerate(KEY) if k[0]==a) for a in range(10)]+[len(KEY)]
for i,k in enumerate(KEY): m=D[k].astype('f4').copy(); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m))
T=(TR[0]+O4).astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0); L.setan((ct.c_int*11)(*A0))
gp=lambda c:c['blk']+c['p']; rd=lambda n:[c for c,_ in pickle.load(open('/tmp/r/rd%s.p'%n,'rb'))]
PR=np.arange(4.005,5.14,.005)
def ip(cs,ks):
    a=np.array([[gp(c)]+ks(c) for c in cs]); a=a[np.r_[True,np.diff(a[:,0])>1e-5]]; return np.stack([np.interp(PR,a[:,0],a[:,1+i]) for i in range(a.shape[1]-1)],1)
C=ip(rd('N'),lambda c:c['eye']); fL=ip(rd('L'),lambda c:c['eye']+[c['lat']]); 
OF=(fL[:,:3]-C)*(.5/np.maximum(.5-fL[:,3],.05))[:,None]
g=PR.searchsorted(4.6); t=np.gradient(C,axis=0); nrm=np.stack([t[:,2],0*t[:,0],-t[:,0]],1); nrm/=np.linalg.norm(nrm,axis=1)[:,None]
w=(OF[g]*nrm[g]).sum(); OF[:g]=nrm[:g]*w
L.setrail(d_(C),d_(OF),len(PR))
G=np.load('/tmp/r/g4.npz'); GH=G['H'].astype('f4').copy(); TY=G['T']&0xffffff
def binary_erosion(m,iterations):
    for _ in range(iterations): m=m&np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1)
    return m
ok=(TY==0x7f7f7f); ok=binary_erosion(ok,iterations=2); xs,zs=G['xs'],G['zs']; ok[:, (xs<-8800)|(xs>-5900)]=0; ok[(zs>3500)|(zs<600)]=0; OK=ok.astype('u1').copy()
L.setgrid.argtypes=[fp,ub,ct.c_int,ct.c_int]+[ct.c_double]*3; L.setgrid(GH.ctypes.data_as(fp),OK.ctypes.data_as(ub),len(xs),len(zs),float(xs[0]),float(zs[0]),20.)
L.score.restype=ct.c_double; L.anneal.restype=ct.c_double; L.setmind.argtypes=[ct.c_double]
L.anneal.argtypes=[ct.c_int,dp,ct.c_int,ct.c_double,ct.c_double,ct.c_int,ct.c_ulonglong,ct.c_int,dp]
L.setpx.argtypes=[ct.c_double]; L.setpx(1.); L.setcart.argtypes=[ct.c_double]; L.setcart(170.)
L.setbox(d_([-8800,-5900,600,3400]))
def score(a,q): q=np.array(q,'f8'); w=(ct.c_int*(5*NM))(); x=(ct.c_double*1)(); v=L.score(a,q.ctypes.data_as(dp),w,x); return v,x[0],np.array(w).reshape(NM,5)
def anneal(a,use,lo,hi,it=6000,seed=1,q0=None):
    q=np.zeros(5+4*NM) if q0 is None else np.array(q0,'f8'); x=(ct.c_double*1)(); v=L.anneal(a,q.ctypes.data_as(dp),use,lo,hi,it,seed,0 if q0 is None else 1,x); return v,x[0],q
def eye(q): q=np.array(q,'f8'); E=np.zeros(3); L.eye(q.ctypes.data_as(dp),E.ctypes.data_as(dp)); return E
def pos(q,i): q=np.array(q,'f8'); E=np.zeros(4); L.posn(q.ctypes.data_as(dp),i,E.ctypes.data_as(dp)); return E
def show(q,a=0):
    v,x,w=score(a,q); s='%.0f x%d | cart p%.3f lat%.2f eye %s yaw %.2f pit %.2f'%(v,x,PR[int(q[0])],q[1],eye(q).round(),q[3],q[4])
    for i in range(NM):
        if q[8+4*i]>=0: P=pos(q,i); s+='\n   %d an%d t%.0f pos %s yaw %.2f clr %d/%d'%(i,*KEY[int(q[8+4*i])],P[:3].round(),P[3],w[i][3],w[i][1] and w[i][0]*w[i][2]//w[i][1])
    return s
