import sys; tag=sys.argv[1]; PER,ON,N0=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
src=open('clip.py').read()
src=src.replace("tag,PX,PY,FL,cpo=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),1","tag,PX,PY,FL,cpo='B',41.3,40.2,59,1")
src=src.replace("if n in(14,15): v|=A","if N0<=n<=N0+30 and (n-N0)%PER<ON: v|=A")
src=src.replace("if n<14:","if n<60:")
i=src.index("    if st['P'] and e.f-st['P']==25"); j=src.index("A=0x80")
src=src[:i]+"""    if e.f>=230:
        k=e.w(0x800AC0E0); print(tag0,'count',k,'dance times',[(round(getpk(p,q)[0],1)) for p in [e.rd(0x800B0598+0x3a0*i,0x3a0) for i in range(k)] for q in range(6) if struct.unpack('>I',p[0x20+24*q:0x24+24*q])[0]>>19==143]); e.stop()
"""+src[j:]
from oracle import getpk; import struct
tag0=tag; exec(compile(src,'b','exec'))
