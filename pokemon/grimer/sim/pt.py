import struct
d=open('/tmp/w/snap.z64','rb').read(); o=lambda a:a-0x8009A8C0+0x46270
W=lambda a:struct.unpack('>I',d[o(a):o(a)+4])[0]; F=lambda a:struct.unpack('>f',d[o(a):o(a)+4])[0]
PB=[0,1250,1300,1250,1000,1200,1200,1300,1300,1200,1300,1300,1200,1350,1150,1000,1150]
pb=struct.unpack('>150h',d[(k:=d.find(struct.pack('>6h',0,1250,1300,1250,1000,1200))):k+300]); print(hex(k))
for i in range(67):
    a=0x800AD4B8+12*i
    if W(a)>>16 in(88,89) or W(a) in(88,89):
        s=W(a+4); n=W(a+8); print(hex(W(a)),n)
        for j in range(n): 
            f=F(s+12*j); print('  ',j,hex(W(s+12*j)),f,'->',pb[int(f)] if 0<f<150 else None,hex(W(s+12*j+4)))
