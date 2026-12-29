from gb import *
m=movie('/mnt/project-files/pokemon/graveler/Graveler5980_one_C.bk2'); print(len(m),[ (i,q) for i,q in enumerate(m) if q!=('',0,0)][:40])
e=Biz('a0',secs=280); t=time.time(); e.step(); 
i=1; lead=None
while time.time()-t<100:
    q=m[i] if i<len(m) and i<330 else ('',0,0); 
    if i>=330: q=('',0,0)
    e.step(*q); i+=1
    if i%100==0 or i in(200,250,300): c=cart(e); print(i,T(e),c,[round(v) for v in (cam(e) or [0])[:3]],flush=True)
    c=cart(e)
    if i>400 and c[0]==1 and c[1]>.60: break
e.save('/srv/bz/w/V60.State'); e.shot('/srv/bz/w/v60.png'); pickle.dump(e.log,open('/srv/bz/w/V60.log','wb')); print('saved',e.n,T(e),cart(e)); e.close()
