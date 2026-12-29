from sq2 import *
C.mkspr(); C.fstest.restype=d_; C.fstest.argtypes=[dp]+[d_]*5; C.setdbg(1)
for f,i in(('a4',0),('a4c',0),('a4c',2)):
    s,t,v,u,b=pickle.load(open('sq2_%s.p'%f,'rb'))[2][i]; print(round(t),sc(v)[1].tolist(),b[4:19].round(1).tolist()); show(t,v); 
    for p in(.0,.06,.12): print(p,C.fstest(P_(b),v[0],v[1],v[2],p,0),flush=True)
