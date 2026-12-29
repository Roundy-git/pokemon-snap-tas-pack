from geo import *
import ctypes as ct
f=lambda x:struct.unpack('>f',struct.pack('>I',x&0xffffffff))[0]
class CC(ct.Structure): _fields_=[('blk',ct.c_int),('m',ct.c_float),('ms',ct.c_float),('sm',ct.c_float),('at',ct.c_float),('tl',ct.c_float*2),('t',ct.c_float*4),('ev',ct.c_int*2),('ki',ct.c_int*4)]
X=ct.CDLL('/srv/st/csim.so'); X.setram(buf); X.par.restype=ct.c_float; X.addkey.argtypes=[ct.c_int]*5+[ct.c_float]*5; X.setb.argtypes=[ct.c_int,ct.c_float,ct.c_uint32,ct.c_uint32]; X.cstep.argtypes=[ct.POINTER(CC),ct.c_float,ct.c_float]
assert X.sizec()==ct.sizeof(CC)
for b_ in (3,4,5):
    K_,_=pickle.load(open('/srv/st/sk%d.p'%b_,'rb'))
    for (bb,j,pid,kind,inv,ini,tar,rate,tr),(at,t,_v) in K_.items(): X.addkey(b_,j,pid==8,int(round(at-t)),kind,f(inv),f(ini),f(tar),f(rate),f(tr))
for b_,ns in ((3,f(0x3f360b84) if 0 else None),(4,3.2880001068115234),(5,2.0339999198913574)):
    if ns: X.setb(b_,ns,*BL[b_]['D'])
X.setb(3,0.7110000252723694,*BL[3]['D'])
def newblk(blk,m,ms):
    c=CC(); c.blk=blk; c.m=m; c.ms=ms; c.ev[0]=c.ev[1]=-1; return c
