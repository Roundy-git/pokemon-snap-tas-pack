from ev import *
w=ldb(open('st/a6.wb','rb').read()); w.nrand=0; w.step=0; I=pickle.load(open('pa_c_3.p','rb')); 
t=time.time(); [fin(w,I[1],I[2]) for _ in range(10)]; print('fin',(time.time()-t)/10); z=fin(w,I[1],I[2]); e=eye(z)
t=time.time(); [scene(z) for _ in range(10)]; print('scene',(time.time()-t)/10); s,m=scene(z)
t=time.time(); b=[best_aim(s,m,e) for _ in range(5)][0]; print('aim',(time.time()-t)/5,b)
t=time.time(); [fast(s,e,at_of(e,b[1],b[2]),m) for _ in range(50)]; print('fast',(time.time()-t)/50)
import inspect,lib; print(inspect.getsource(lib.compose)); print(inspect.getsource(best_aim)); print(inspect.getsource(prep))
