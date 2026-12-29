import struct
rom=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
def o(a): return a-0x8009A8C0+0x46270
def w(a): return struct.unpack('>I',rom[o(a):o(a)+4])[0]
def f(a): return struct.unpack('>f',rom[o(a):o(a)+4])[0]
for i in range(67):
    a=0x800AD4B8+12*i
    if w(a)==16:
        for j in range(w(a+8)): b=w(a+4)+12*j; print(j,f(b),hex(w(b+4)),hex(w(b+8)))
