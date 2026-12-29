import struct
d=open('/tmp/m/ram.bin','rb').read()
W=lambda a:struct.unpack('>I',d[a&0x7fffff:(a&0x7fffff)+4])[0]
F=lambda a:struct.unpack('>f',d[a&0x7fffff:(a&0x7fffff)+4])[0]
for i in range(200):
    a=0x800AD4B8+8*i
    if W(a)>>16 in(89,88) or W(a) in(89,88): 
        p=W(a+4); print(i,hex(W(a)),hex(p),[(F(p+8*k),hex(W(p+8*k+4))) for k in range(10)],[hex(W(p+4*k)) for k in range(24)])
for a in (0x800acc78,0x800acc78+60,0x800acc78+72):pass
for k in range(12):
    a=0x800acc78+12*k; print(k,F(a),hex(W(a+4)),hex(W(a+8)))
for i in range(64):
    if W(0x800AD4B8+8*i)in(89,): print(i,hex(W(0x800AD4BC+8*i)))
print(d[0x0B0598:0x0B0598+0x40].hex())
