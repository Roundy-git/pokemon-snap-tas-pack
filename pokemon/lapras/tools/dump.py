import struct
rom=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
B=0x55C110-0x802C40A0
w=lambda a:struct.unpack('>I',rom[a+B:a+B+4])[0]; f=lambda a:struct.unpack('>f',rom[a+B:a+B+4])[0]; h=lambda a:struct.unpack('>H',rom[a+B:a+B+2])[0]
a=0x802CBEE4
for i in range(17): print('def',w(a+16*i),*[hex(w(a+16*i+4*k)) for k in range(1,4)])
names={}
print('anims lapras')
for x in range(0x802CDB5C,0x802CDC60,20): print(hex(x),f(x),f(x+4),hex(w(x+8)),hex(w(x+12)),hex(w(x+16)))
for n in (0x802CDC60,0x802CDC80,0x802CDCA0,0x802CDCD0,0x802CDD40,0x802CDD80,0x802CDE48,0x802CDE78,0x802CDEF8,0x802CDF98,0x802CDFD8):
    print('trans',hex(n)); x=n
    while 1:
        print('  ',w(x),hex(w(x+4)),f(x+8),hex(w(x+12)))
        if w(x)==0x3a or x>n+0x100: break
        x+=16
print('rand',[(w(0x802CDE30+8*i),hex(w(0x802CDE34+8*i))) for i in range(4)])
print('init',[hex(w(0x802CE038+4*i)) for i in range(14)],[f(0x802CE038+16+4*i) for i in range(7)])
