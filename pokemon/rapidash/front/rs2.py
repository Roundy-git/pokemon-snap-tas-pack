import ctypes as ct,pickle,numpy as np,math,json,sys
L=ct.CDLL('/tmp/r/librs2.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ub=ct.POINTER(ct.c_ubyte); ip=ct.POINTER(ct.c_int); keep=[]
def d_(a): a=np.ascontiguousarray(a,'f8'); keep.append(a); return a.ctypes.data_as(dp)
D={}
for k in range(4): D.update(pickle.load(open('/tmp/r/mk0_%d.p'%k,'rb')))
TR=D.pop('terrain'); KEY=sorted(k for k in D); A0=[next(i for i,k in enumerate(KEY) if k[0]==a) for a in range(6)]+[len(KEY)]
for i,k in enumerate(KEY): m=D[k].astype('f4').copy(); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m))
T=TR[0].astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0); L.setan((ct.c_int*7)(*A0))
N=pickle.load(open('/tmp/r/a4N.p','rb')); Lf=pickle.load(open('/tmp/r/a4L.p','rb'))
gp=lambda c:c['blk']+c['p']
PR=np.arange(0.005,1.995,.005); a=np.array([[gp(c[0]),*c[0]['eye']] for c in N]); b=np.array([[gp(c[0]),c[0]['lat'],*c[0]['eye']] for c in Lf])
a=a[np.r_[True,np.diff(a[:,0])>1e-5]]; b=b[np.r_[True,np.diff(b[:,0])>1e-5]]
C=np.stack([np.interp(PR,a[:,0],a[:,1+i]) for i in range(3)],1); Q=np.stack([np.interp(PR,b[:,0],b[:,2+i]) for i in range(3)],1); la=np.interp(PR,b[:,0],b[:,1])
OF=(Q-C)*(.5/np.maximum(.5-la,.05))[:,None]; i0=np.argmax(PR>.3); OF[:i0]=OF[i0]
L.setrail(d_(C),d_(OF),len(PR))
# paths by runner index in list order (path1, path2, path3)
obs=[q['o'] for q in N[2][1] if q['beh']==1]; PATH=[]
for i,o in enumerate(obs):
    p=[]
    for c,P in N:
        for q in P or []:
            if q['o']==o and q['beh']==1 and q['id']==78: p.append((q['x'],q['y'],q['z'],q['yaw'],c['T']))
    p=np.array(p); PATH.append(p); L.setpath(i,d_(p[:,:4]),len(p))
g=np.load('/tmp/r/g10.npz'); GH=g['H'].astype('f4').copy(); TY=g['T']&0xffffff; OK=((TY!=0xff4c19)&(TY!=0xffffff)).astype('u1').copy(); xs,zs=g['xs'],g['zs']
def island(x,z,er=2):
    from collections import deque
    al=(TY==0x7f7f7f)|(TY==0x7f4c00); s=(int(round((z-zs[0])/20)),int(round((x-xs[0])/20))); m=np.zeros(al.shape,'u1'); q=deque([s]); m[s]=1
    while q:
        a,b=q.popleft()
        for c,d in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if al[c,d] and not m[c,d]: m[c,d]=1; q.append((c,d))
    for _ in range(er): k=m.copy(); k[1:]&=m[:-1]; k[:-1]&=m[1:]; k[:,1:]&=m[:,:-1]; k[:,:-1]&=m[:,1:]; m=k
    return m
OK=np.ascontiguousarray(island(1912,454))
L.setgrid.argtypes=[fp,ub,ct.c_int,ct.c_int]+[ct.c_double]*3; L.setgrid(GH.ctypes.data_as(fp),OK.ctypes.data_as(ub),len(xs),len(zs),float(xs[0]),float(zs[0]),float(xs[1]-xs[0]))
L.score.restype=ct.c_double; L.anneal.restype=ct.c_double; L.setmind.argtypes=[ct.c_double]
L.anneal.argtypes=[ct.c_int,dp,ct.c_int,ct.c_double,ct.c_double,ct.c_int,ct.c_ulonglong,ct.c_int,dp]
def box(*v): L.setbox(d_(v))
def pr(lo,hi): L.setpr(d_(lo),d_(hi))
box(-800,3600,-1500,3500); pr([0,0,0],[len(p)-1 for p in PATH])
def score(a,q): q=np.array(q,'f8'); w=(ct.c_int*25)(); x=(ct.c_double*1)(); v=L.score(a,q.ctypes.data_as(dp),w,x); return v,x[0],np.array(w).reshape(5,5)
def anneal(a,use,lo,hi,it=6000,seed=1,q0=None):
    q=np.zeros(25) if q0 is None else np.array(q0,'f8'); x=(ct.c_double*1)(); v=L.anneal(a,q.ctypes.data_as(dp),use,lo,hi,it,seed,0 if q0 is None else 1,x); return v,x[0],q
def eye(q): q=np.array(q,'f8'); E=np.zeros(3); L.eye(q.ctypes.data_as(dp),E.ctypes.data_as(dp)); return E
def pos(q,i): q=np.array(q,'f8'); E=np.zeros(4); L.posn(q.ctypes.data_as(dp),i,E.ctypes.data_as(dp)); return E
def show(q,a):
    v,x,w=score(a,q); s='%.0f x%d | cart p%.3f lat%.2f eye %s yaw %.2f pit %.2f'%(v,x,PR[int(q[0])],q[1],eye(q).round(),q[3],q[4])
    for i in range(5):
        if q[8+4*i]>=0: P=pos(q,i); s+='\n   %s%s an%d t%.1f pos %s yaw %.2f %s clr %d/%d'%('*' if i==a else ' ',['p1','p2','p3','f1','f2'][i],*KEY[int(q[8+4*i])],P[:3].round(),P[3],'idx %d'%q[5+4*i] if i<3 else '',w[i][3],w[i][1] and w[i][0]*w[i][2]//w[i][1])
    return s
if __name__=='__main__':
    print(len(PR),[len(p) for p in PATH],A0,[p[0].round(1) for p in PATH])
