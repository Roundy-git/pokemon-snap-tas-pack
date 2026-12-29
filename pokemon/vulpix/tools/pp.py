from sr import *
w=ldw('w_%s.p'%sys.argv[1]); w.nrand=0
for f in sys.argv[2:]:
    o=pickle.load(open(f,'rb'))[0]; print(f,o[0],o[2]); z=cpw(w)
    for a in o[1]:
        AL.doact(co.c,C.byref(z),C.byref(Act(*a))); of=OFFW[z.c.blk]; print('  ',a,'step',z.step-w.step,'q %.3f'%q(z),'nr',z.nrand,[(round(v.x+of[0]),round(v.z+of[1]),SN[v.st]) for v in z.v])
