import struct
b=open('/srv/bz/w/bbram.bin','rb').read()
u=lambda a:struct.unpack('>I',b[a&0x7fffff:][:4])[0]; f=lambda a:struct.unpack('>f',b[a&0x7fffff:][:4])[0]
N={0x80121410:'idle120',0x80123320:'idle320',0x80124c20:'idle50?',0x8011f9d0:'walk80',0x80120850:'run80',0x80125f00:'pester80',0x80126680:'hit70',0x80121a50:'lie20',0x80125130:'getup142',0x801283c0:'eat176'}
for j in range(18):
    a=0x800ac120+12*j; p=int(f(a)); print(j,hex(u(a+4)),N.get(u(a+4)),p,struct.unpack('>h',b[(0x800ae59c&0x7fffff)+2*p:][:2])[0] if p>0 else 'facing')
i=None
