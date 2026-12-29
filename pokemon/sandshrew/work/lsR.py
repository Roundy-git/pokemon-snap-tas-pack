from psr import *
w=ldb(open(sys.argv[1],'rb').read()); w.nrand=0; w.step=0
for f in sys.argv[2:]:
    I=pickle.load(open(f,'rb')); 
    if isinstance(I,list): I=(I[0][0],I[0][1],28.)
    z=cpw(w); print(f,I[0])
    for a in I[1]: m,s=z.c.m,z.step; doact(z,a); print('  ',a,'moves %.1f'%((z.c.m-m)/.00033),'steps',z.step-s,'at',z.step,'m %.4f'%z.c.m,[(SN[v.st],round(v.x),round(v.z)) for v in z.v[3:6]])
    m,s=z.c.m,z.step; n=it(); VL.tofin(co.c,C.byref(z),fl(I[2]),C.byref(n)); print('  tail moves %.1f'%((z.c.m-m)/.00033),'steps',z.step-s)
