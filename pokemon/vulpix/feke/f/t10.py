from rl2 import *
w=ldw('w_N2.p'); w.nrand=0; o=pickle.load(open('hv_N2_1.p','rb'))[0]; z=replay(w,o[1],o[2]); e=eye(z); b=shot(z); at=at_of(e,b[1],b[2])
t=time.time(); 
for _ in range(50): s,m=scene(z)
print('scene',(time.time()-t)*20,'ms'); t=time.time()
for _ in range(50): r=fast(s,e,at,m)
print('fast',(time.time()-t)*20,r.total); print(s['tris'].shape,s['seg'])
t=time.time()
for _ in range(50): r=fast(s,e,at,m,cut=5000)
print('fast cut',(time.time()-t)*20,r.total)
