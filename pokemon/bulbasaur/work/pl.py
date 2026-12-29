# show where a sequence leads: pl.py LOG T "[w,x,z,...]"
from sq2 import *
C.seq2.restype=d_; C.seq2.argtypes=[dp,dp,ct.c_int]+[d_]*4+[dp]
C.setdbg(1); s0,f=s0of(sys.argv[1],int(sys.argv[2])); u=np.array(eval(sys.argv[3]),'f8'); b=np.zeros(24)
print(f['T'],f['q'],s0.round().tolist(),C.seq2(P_(s0),P_(u),len(u)//3,f['q'][0],.00008,.025,.06,P_(b)),b[:4])
