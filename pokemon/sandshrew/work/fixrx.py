from ride import *
n=sys.argv[1]; g=G('rx',30); g.load(n); rx,ry=struct.unpack('>2i',g.e.rd(0x80382C14,8)); ax=g.e.rf(0x80382C28); ay=g.e.rf(0x80382C2C); sx,sy=g.e.rf(0x80382CB8),g.e.rf(0x80382CBC); w=ldb(open('st/%s.wb'%n,'rb').read())
print('game',rx,ry,ax,ay,sx,sy,'w',w.c.rx,w.c.ry,w.c.ax,w.c.ay,w.c.sx,w.c.sy,'g',g.z.rx,g.z.ax,g.z.sx)
for z in (w.c,g.z): z.rx,z.ry,z.ax,z.ay,z.sx,z.sy=rx,ry,ax,ay,sx,sy
g.save(n+'f'); open('st/%sf.wb'%n,'wb').write(bytes(w)); g.e.close()
