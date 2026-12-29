from sr import *
w=ldw('w_M1.p'); w.nrand=0; Q=[]
for f in glob.glob('fin_M1_*.p')+glob.glob('sr_M1_*.p'):
    for o in pickle.load(open(f,'rb')):
        z=replay(w,o[1],o[2]); Q.append((AL.guess(C.byref(z),(C.c_float*12)())-o[0],o,z))
Q.sort(key=lambda q:-q[0])
for d,o,z in Q[:9]+Q[30:33]+Q[-4:]:
    b=shot(z); e=eye(z); az=[math.atan2(v.x-e[0],v.z-e[2]) for v in z.v]; rel=lambda a:round((a-az[0]+math.pi)%(2*math.pi)-math.pi,2); print(round(d),b[0],sd(b[3]),'|',desc(z),'az',[rel(a) for a in az],'aim',rel(b[1]),'an',[(v.an,round(v.at)) for v in z.v])
