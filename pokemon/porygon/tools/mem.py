import struct
class Ram:
    def __init__(s,b): s.b=b
    def u(s,a,n=1): r=struct.unpack_from('>%dI'%n,s.b,a&0x7fffff); return r[0] if n==1 else r
    def f(s,a,n=1): r=struct.unpack_from('>%df'%n,s.b,a&0x7fffff); return r[0] if n==1 else r
    def h(s,a): return struct.unpack_from('>h',s.b,a&0x7fffff)[0]
