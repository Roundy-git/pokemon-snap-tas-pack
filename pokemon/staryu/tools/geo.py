import ctypes as CT,struct,math,numpy as np
b=open('/srv/st/ram4.bin','rb').read(); buf=CT.create_string_buffer(b,len(b))
P=CT.CDLL('/srv/st/path.so'); P.setram(buf); P.evalp.argtypes=[CT.c_uint32,CT.c_float,CT.c_int,CT.POINTER(CT.c_float)]; P.uni.restype=CT.c_float; P.uni.argtypes=[CT.c_uint32,CT.c_float,CT.c_int]; PERR=CT.c_int.in_dll(P,'ERR')
W=lambda a:struct.unpack('>I',b[a&0x3fffff:(a&0x3fffff)+4])[0]; F=lambda a:struct.unpack('>f',b[a&0x3fffff:(a&0x3fffff)+4])[0]
BL={}
p=W(0x80366BA4+8)
while W(p+8)>>24==0x80: p=W(p+8)
while p>>24==0x80:
    de=W(p+4); g=W(de); ma=W(g+0x18); BL[W(p)]=dict(off=[100*F(de+4+4*i) for i in range(3)],yaw=F(de+0x10),D=[W(W(ma+4*j)+4) for j in(1,2)],dur=F(g+0x1c)); p=W(p+0xc)
def J(blk,j,p,fix=1):
    o=(CT.c_float*3)(); P.evalp(BL[blk]['D'][j],p,fix,o); f=BL[blk]['off']; return np.array([o[i]+f[i] for i in range(3)])
def rail(blk,p,lat,fix=1): return J(blk,0,p,fix)*(1-lat)+J(blk,1,p,fix)*lat
import pickle
KEYS=pickle.load(open('/srv/st/keys.p','rb'))
def f32(x): return struct.unpack('f',struct.pack('f',x))[0]
def val(blk,j,m):
    at=100*m; ks=sorted(k[2] for k in KEYS if k[0]==blk and k[1]==j); s=max([k for k in ks if k<=at+1e-6] or [ks[0]]); k,inv,a,b_,r,tr,D=KEYS[(blk,j,s)]; t=at-s
    if k==2: return a+t*r
    if k==1: return a
    q=t*inv; q2=q*q; q3=q2*q; h=2*q3-3*q2+1   # hermite
    return a*h+b_*(1-h)+(r*(q3-2*q2+q)+tr*(q3-q2))/inv
def rail(blk,p,lat,fix=1): return J(blk,0,f32(val(blk,0,p)),fix)*(1-lat)+J(blk,1,f32(val(blk,1,p)),fix)*lat
