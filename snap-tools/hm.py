import struct,math
d=open('/tmp/w/ram2.bin','rb').read()
W=lambda a:struct.unpack('>I',d[a&0x7fffff:(a&0x7fffff)+4])[0]
F=lambda a:struct.unpack('>f',d[a&0x7fffff:(a&0x7fffff)+4])[0]
hm=W(0x800E6B30); tree=W(hm+4); blk=W(0x80366BAC); desc=W(blk+4); idx=W(blk); wp=[F(desc+4+4*i) for i in range(3)]
if idx==2: # shift to block3 frame
    desc=W(W(blk+12)+4); wp=[F(desc+4+4*i) for i in range(3)]
BAD={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
def ground(x,z):
    X,Z=x/100+wp[0],z/100+wp[2]; n=tree
    while 1:
        if F(n)*X+F(n+4)*Z+F(n+8)<=0: p,c=W(n+0x18),W(n+0x10)
        else: p,c=W(n+0x14),W(n+0xc)
        if p: break
        if not c: return None
        n=c
    h=-(F(p)*X+F(p+4)*Z+F(p+12))/F(p+8) if F(p+8) else 0
    return (h-wp[1])*100,(W(p+16)>>8)&0xffffff
def walk(a,b,stop=50,step=2.64,R=50.4):
    x,z=a; 
    while True:
        dx,dz=b[0]-x,b[1]-z; D=math.hypot(dx,dz)
        if D<stop+step: return True,(x,z)
        ux,uz=dx/D,dz/D
        for q in((x+ux*step,z+uz*step),(x+ux*R,z+uz*R)):
            g=ground(*q)
            if g is None or g[1] in BAD: return False,(x,z)
        x+=ux*step;z+=uz*step
