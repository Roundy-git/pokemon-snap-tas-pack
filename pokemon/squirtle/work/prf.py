from raq import *
w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; w.near=1e9; w.step=0; f=sorted(glob.glob('pl_a/*.p'),reverse=True)[0]; q=pickle.load(open(f,'rb'))
t=time.time(); [fin(w,q[1],q[2]) for _ in range(200)]; print('fin ms',(time.time()-t)*5)
z=fin(w,q[1],q[2]); quick(z,q[3]); t=time.time(); [scene(z) for _ in range(200)]; print('scene',(time.time()-t)*5)
s,m=scene(z); e,y,p=view(z,q[3]); t=time.time(); [fast(s,e,at_of(e,y,p),m) for _ in range(200)]; print('fast',(time.time()-t)*5); print(len(s['tris']),len(s['mats']))
import cProfile; cProfile.run('[scene(z) for _ in range(100)]',sort=1)
