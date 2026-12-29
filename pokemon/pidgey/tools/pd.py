import sys; sys.path.insert(0,'/tmp/w')
from sim import *; import ctypes as ct,numpy as np
L=ct.CDLL('/tmp/w/libpd.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ip=ct.POINTER(ct.c_int); D_=lambda a:a.ctypes.data_as(dp)
PM={}
for k in range(4): PM.update(pickle.load(open('/tmp/w/pd%d.p'%k,'rb')))
terr=PM.pop('terrain'); keep=[]; ID={}
for i,(k,v) in enumerate(sorted(PM.items())):
    m=(v[0][1].astype('f8')-np.array([200.,250.,-1140.])).astype('f4').copy(); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m)); ID[k]=i
tT=terr[0].astype('f4').copy(); tC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); keep+=[tT,tC]; L.sett(tT.ctypes.data_as(fp),len(tT),tC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0); L.setoff.argtypes=[ct.c_double]*2
L.setrow.argtypes=[ct.c_int,ct.c_int]+[ct.c_double]*4+[ct.c_int]*2; L.setcon.argtypes=[ct.c_double]*6
MX={0:49.5,1:51,2:48,3:32}
for i,k in enumerate('ace'):
    last=None
    for t in range(max(TAB[k])+1):
        if t in TAB[k]: last=TAB[k][t]
        else: TAB[k][t]=last
        P,Y,a,h=last; L.setrow(i,t,*P,Y,ID[(h,min(MX[h],max(0,round(2*a)/2)))],h)
L.score.restype=ct.c_double; L.score.argtypes=[dp,ct.c_int,ip,dp]; L.search.argtypes=[ct.c_ulonglong,ct.c_double,ct.c_int,ct.c_int,dp,ct.c_int]
def score(q,mi): q=np.array(q,'f8'); o=(ct.c_int*15)(); r=(ct.c_double*1)(); v=L.score(D_(q),mi,o,r); return v,r[0],np.array(o).reshape(3,5).tolist()
def search(seed,secs,mi,it=1500,cap=2000): o=np.zeros((cap,11)); n=L.search(seed,secs,mi,it,D_(o),cap); return o[:n]
def ph(q): return photo((150,220,q[0]),q[1],q[2],[(k,int(q[3+i]+.5),q[6+i]) for i,k in enumerate('ace')])
if __name__=='__main__':
    v=(152.9427-150,229.0889-220,-1041.13465+1023.56384); y=math.atan2(v[0],v[2]); p=math.asin(v[1]/20); q=[-1023.56,y,p,698,722,888,0,0,0]
    print(score(q,2)); r=prun([ph(q)])[0]; print(r['score'],r['wide'][:3],r['px'][:3],r['clr'][:3],r['ctr'][:3])
    t0=time.time(); 
    for _ in range(300): score(q,2)
    print('per s',300/(time.time()-t0))
