import sys,pickle; from oraclev import *
def k0(r): return min((k for k in range(12) if struct.unpack('>I',r[0x20+24*k:0x24+24*k])[0]>>19==75),key=lambda k:abs(getpk(r,k)[3]+803.3)+abs(getpk(r,k)[1]-1737.7))
def sw(r,k):
    a=bytearray(r); a[0x20:0x38],a[0x20+24*k:0x38+24*k]=r[0x20+24*k:0x38+24*k],r[0x20:0x38]; return bytes(a)
T=[];P=[]
for t in sys.argv[1:]:
    a,L,ph=pickle.load(open(f'/tmp/w/re_{t}.p','rb'))
    for i in range(60):
        r=ph[i*0x3a0:(i+1)*0x3a0]; g=[getpk(r,k) for k in range(12) if struct.unpack('>I',r[0x20+24*k:0x24+24*k])[0]>>19==75]
        c=struct.unpack('>6f',r[8:32])
        if len(g)>=3 and 1700<c[0]<1850 and c[2]<0: r=sw(r,k0(r)); T.append((t,i,[round(x,1) for x in c[:3]],round(math.atan2(c[3]-c[0],c[5]-c[2]),4) if 0 else c,[round(x[0],1) for x in g])); P.append(r)
import math
o=prun(P) if P else []
for (t,i,c,q,g),x in zip(T,o): print(t,i,c,'yaw %.4f pit %.4f'%(math.atan2(q[3]-q[0],q[5]-q[2]),math.asin((q[4]-q[1])/20)),g,x['score'],x['same'],x['clr'][:5])
