from raq import *
w=ldb(open('st/pa.wb','rb').read()); q=pickle.load(open(sorted(glob.glob('pl_c/*.p'))[-1],'rb'))
t=time.time(); 
for _ in range(300): z=fin(w,q[1],q[2])
print('fin ms',(time.time()-t)/.3, [(round(v.x,3),round(v.z,3),v.at) for v in z.v], z.c.m)
