from s3 import *
f=sorted(glob.glob('pool/*.p'))[0]; w=wb(open('st/w_d0.wb','rb').read()); r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); geo(z); y,p=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value
M=scene(z); e=tuple(z.c.eye); s,m=compose('volcano',5,M,e); 
s2=dict(s); sg=s['seg']; a=sg[0][2]; s2['seg']=np.array([(-1,0,0)]+[tuple(q) for q in sg[1:]],np.int32)
for S in (s,s2):
    fast(S,e,at_of(e,y,p),m); t=time.time()
    for i in range(300): q=fast(S,e,at_of(e,y+.0005*(i%20),p),m)
    print((time.time()-t)/300*1000,'ms',[(fast(S,e,at_of(e,y+d,p),m).total,list(fast(S,e,at_of(e,y+d,p),m).clr[:3]),list(fast(S,e,at_of(e,y+d,p),m).tot[:3])) for d in (0,.05,.1)])
print(s['seg'])
