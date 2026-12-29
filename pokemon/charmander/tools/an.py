import struct
d=open('/tmp/r/ram4.bin','rb').read()
W=lambda a:struct.unpack('>I',d[a&0x7fffff:(a&0x7fffff)+4])[0]; F=lambda a:struct.unpack('>f',d[a&0x7fffff:(a&0x7fffff)+4])[0]
names='idle howl walk run shakehands fall lie hit jump roar'.split(); hd=[(0.5,60),(0.7,80),(0.4,32),(1,32),(0.5,30),(0.4,50),(0.5,48),(0.4,60),(1,100),(0.5,55)]
# headers are consecutive 20-byte structs
pat=b''.join(struct.pack('>2f',*hd[0]) for _ in [0]); i=-1; H={}
while 1:
    i=d.find(pat,i+1)
    if i<0: break
    if all(abs(F(i+20*k)-hd[k][0])<1e-4 and F(i+20*k+4)==hd[k][1] for k in range(10)):
        H={W(i+20*k+8):names[k] for k in range(10)}; print(hex(i))
for i in range(67):
    a=0x800AD4B8+12*i
    if W(a)>>16==4: 
        s,n=W(a+4),W(a+8)
        for j in range(n): print(j,'pose',F(s+12*j),hex(W(s+12*j+4)),H.get(W(s+12*j+4)),hex(W(s+12*j+8)))
