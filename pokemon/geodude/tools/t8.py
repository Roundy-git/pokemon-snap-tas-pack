from ge import *; import glob,time
L.polish.restype=ct.c_double; L.polish.argtypes=[ct.c_int,dp,ip,ct.c_int,ct.c_double,ct.c_double,dp,dp,ip,ip]
L.cloud.argtypes=[ct.c_int,dp,ip,ct.c_int,ct.c_double,ct.c_int,dp,dp,dp,ct.c_int]; L.seed.argtypes=[ct.c_ulonglong]
s=int(sys.argv[1]); np.random.seed(s+90); L.seed(s+177)
R=np.concatenate([pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/t5*.p')]); 
Q=np.concatenate([pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/t6*.p')]); Q=Q[np.argsort(-Q[:,10])][:300]; R=np.concatenate([R,Q]); t0=time.time(); O=[]; best=[]
lo,hi=da([.93,0,-10.3]),da([.95,.3,10.3])
while time.time()-t0<float(sys.argv[2]):
    r=R[np.random.randint(len(R))]; q=da(r[:5]); st=ia(r[5:7]); v=L.polish(1,q,st,3000,4.,1.,lo,hi,ia([25,143]),ia([60,149])); best.append((round(v,1),st[0]+1,st[1]+1))
    if v<4462: continue
    o=np.zeros((2000,12)); n=L.cloud(1,q,st,2500,.05,256,lo,hi,o.ctypes.data_as(dp),2000); O.append(o[:n])
O=np.concatenate(O); O=O[O[:,8]>=4460]; O=O[np.argsort(-O[:,8])][:1500]; pickle.dump(O,open('/tmp/w/t8_%d.p'%s,'wb')); print(len(O),sorted(best)[::-1][:6])
