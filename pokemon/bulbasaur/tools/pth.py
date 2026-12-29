import struct
b=open('/srv/bz/w/bbram.bin','rb').read()
u=lambda a:struct.unpack('>I',b[a&0x7fffff:][:4])[0]; f=lambda a:struct.unpack('>f',b[a&0x7fffff:][:4])[0]
o=u(0x8004A9F4)
while o:
    q=u(o+0x58)
    if q>>24==0x80 and u(q)==1 and u(q+0x88)==1:
        p=u(q+0xe0) if 0 else None
        for k in range(0,0x120,4):
            a=u(q+k)
            if a>>24==0x80 and a>0x80100000:
                n=struct.unpack('>4h',b[a&0x7fffff:][:8])
                if n[0]==0 and 2<n[1]<40: 
                    pts=u(a+8); print(hex(k),hex(a),n,hex(pts)); 
                    if pts>>24==0x80: print([[round(f(pts+12*i+4*j)*100) for j in range(3)] for i in range(n[1]+1)])
    o=u(o+4)
