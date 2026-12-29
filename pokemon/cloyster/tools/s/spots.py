import sys,ctypes as ct,struct,numpy as np,math
sys.path[:0]=['/tmp/cl','/tmp/cl/s']
from M import Ram
buf=ct.create_string_buffer(open('/tmp/cl/ram2900.bin','rb').read(),0x800000); r=Ram('/tmp/cl/ram2900.bin')
Z=ct.CDLL('/tmp/cl/s/snapsim.so'); Z.setram(buf); Z.uni.restype=ct.c_float; Z.uni.argtypes=[ct.c_uint32,ct.c_float,ct.c_int]; Z.evalp.argtypes=[ct.c_uint32,ct.c_float,ct.c_int,ct.POINTER(ct.c_float)]
b=r.w(0x80366BAC)
def info(b):
    d=r.w(b+4); g=r.w(d); print('block',r.w(b),'reversed',r.w(d+0x14),'yaw',r.rf(d+0x10),'pos',[r.rf(d+4+4*i)*100 for i in range(3)],'gfx',[hex(r.w(g+4*i)) for i in range(12)])
    cp=r.w(b+0x18); 
    for j in range(2):
        o=r.w(cp+4*(j+1)); a=r.w(o+0x6c); print(' line',j+1,'cur',[r.rf(o+0x1c+4*i) for i in range(3)])
        while a>>24==0x80: print('   ',hex(a),r.b[(a&0x7fffff)+4],r.b[(a&0x7fffff)+5],[round(r.rf(a+8+4*i),5) for i in range(6)],hex(r.w(a+0x20))); a=r.w(a)
p=b
if __name__=='__main__':
    info(r.w(b+8)); info(b); info(r.w(b+12))
