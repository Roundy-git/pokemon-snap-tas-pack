from raq import *
w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; w.near=1e9; w.step=0
q=pickle.load(open(sorted(glob.glob('pl_c/*.p'))[-1],'rb'))
for secs,T0,R,T in ((8,30,q[1],q[2]),(12,300,[(2,28,70,-9,32768,2,7)]*4,150)):
    v,R2,T2,ev=panq(w,R,T,secs,5,T0); z=fin(w,R2,T2); print(round(v),'ev/s',ev/secs,'pic',shot(z)[0],len(R2),T2,z.nrand,dsc(z))
