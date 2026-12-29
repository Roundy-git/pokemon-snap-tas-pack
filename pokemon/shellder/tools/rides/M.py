import struct
class Ram:
    def __init__(s,p): s.b=open(p,'rb').read()
    def w(s,a): return struct.unpack_from('>I',s.b,a&0x7fffff)[0]
    def h(s,a): return struct.unpack_from('>h',s.b,a&0x7fffff)[0]
    def rf(s,a): return struct.unpack_from('>f',s.b,a&0x7fffff)[0]
