import sys; sys.argv=['x','/srv/v/w_K2.wb','1','1','zz']; exec(open('/srv/v/f3/vk.py').read().split("if __name__")[0]); w=ldw(wf); w.nrand=0
f=sorted(glob.glob('/srv/v/pool/VK2_*'),reverse=True)[0]; o=pickle.load(open(f,'rb')); print(f,o); B=judv(w,o[1]); print(B[0],B[6])
t=time.time(); n=0
while time.time()-t<2: vt(w,o[1]); n+=1
print('vtail+replay/s',n/2)
z=cpw(w); t=time.time(); n=0
while time.time()-t<1: z2=cpw(w); [None for _ in range(0)]; run(z2,[(0,200,0,0)]); n+=200
print('steps/s (python loop)',n)
for real_ in (0,1):
    on(bool(real_)); C.c_int.in_dll(AL,'NREAL').value=0; TT[:]=[0,0]; r=anneal(w,4,o[1],8,5,50); print('real',real_,'evals/s',r[3]/8,'cb/s',TT[1]/8,'cb time share',TT[0]/8,r[0])
on(False)
