from sr2 import *
f=sys.argv[1]; n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,o[1],o[2],o[3])
a,b=cpw(w),cpw(w)
for i,u in enumerate(L):
    wstep(a,*u); AL.wstep(co.c,C.byref(b),*[int(q) for q in u])
    if bytes(a)!=bytes(b): 
        d=[k for k in range(3) if bytes(a.v[k])!=bytes(b.v[k])]; print(i,'cart',bytes(a.c)!=bytes(b.c),d,P(a),P(b),[k for k in range(8) if bytes(a.it[k])!=bytes(b.it[k])]); 
        for k in d: print([(q[0],getattr(a.v[k],q[0]),getattr(b.v[k],q[0])) for q in Vx._fields_ if getattr(a.v[k],q[0])!=getattr(b.v[k],q[0])])
        break
else: print('same',len(L),geo(b),dsc(b))
print('claimed',o[0])
