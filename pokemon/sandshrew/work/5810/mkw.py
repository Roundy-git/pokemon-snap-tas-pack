# mkw.py world plan out : world after the plan's last throw
import sys; from psr import *
w=ldb(open(sys.argv[1],'rb').read()); w.nrand=0; w.step=0; I=pickle.load(open(sys.argv[2],'rb')); z=pos(w,I[1]); open(sys.argv[3],'wb').write(bytes(z)); print(I[1],'di',z.c.di,dsc(z))
