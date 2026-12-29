import struct
r=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
B=0x8012A0C0-0x1F5E70
o=lambda v:v-B
u=lambda a:struct.unpack('>I',r[o(a):o(a)+4])[0]
f=lambda a:struct.unpack('>f',r[o(a):o(a)+4])[0]
def s(a):return struct.unpack('>i',r[o(a):o(a)+4])[0]
W=0x8012A0E8
bs=u(W);print(hex(bs),hex(u(bs)),hex(u(bs+4)))
names={0x84:'Ditto',0x46:'Weepinbell',0x47:'Victreebel',0x27:'Jigglypuff',0x6d:'Koffing',0x90:'Articuno',0x259:'ArtEgg',0x7c:'Jynx',0x58:'Grimer',0x29:'ZUBAT',0x59:'Muk',0x81:'Magikarp'}
def blocks():
    p=u(bs);out=[]
    while u(p):
        out.append(u(p));p+=4
    return out
if __name__=='__main__':
  for i,b in enumerate(blocks()):
    g=u(b)
    print('BLOCK',i,hex(b),'pos',[round(f(b+4+4*k),3) for k in range(3)],'yaw',round(f(b+16),3),'rev',u(b+20),'gfx',hex(g),'road',hex(u(g+16)),'nctl',u(g+20),'anim',hex(u(g+24)),'dur',u(g+28))
    q=u(b+0x1c)
    while q and u(q)!=0xffffffff:
        print('  ',names.get(u(q),hex(u(q))),'beh',s(q+4),'t',[round(f(q+8+4*k),3) for k in range(3)],'rot',[round(f(q+20+4*k),2) for k in range(3)],'path',hex(u(q+0x2c)));q+=0x30
