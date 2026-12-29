from ctl import *
e=Biz('p0')
for _ in range(10): e.step()
e.load('/srv/bz/w/q6_0.State'); e.step('Z')
for ob in (OB,2149489624):
    do=e.w(ob+0x48); b=e.rd(do,0x100)
    for i,v in enumerate(struct.unpack('>64I',b)):
        z=struct.unpack('>f',struct.pack('>I',v))[0]
        if 1.3<z<1.6 or 4<z<4.3: print(hex(ob),'do+',hex(4*i),z)
        if v>>24==0x80 and v&3==0 and v<0x80400000:
            for j,z in enumerate(struct.unpack('>32f',e.rd(v,128))):
                if 1.4<z<1.55 or 4.1<z<4.2: print(hex(ob),hex(4*i),hex(v),hex(4*j),z)
e.close()
