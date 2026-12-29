import struct,collections
d=open('/tmp/sh/ram2.bin','rb').read(); W=lambda a:struct.unpack('>I',d[a&0x7fffff:(a&0x7fffff)+4])[0]; F=lambda a:struct.unpack('>f',d[a&0x7fffff:(a&0x7fffff)+4])[0]
N={79:'Slowpoke',80:'Slowbro',90:'SHELLDER',91:'Cloyster',603:'BITER',1020:'LAUNCHER',1021:'l1021',54:'Psyduck',60:'Poliwag',129:'Magikarp',137:'Porygon',11:'Metapod',45:'Vileplume',25:'Pikachu',1:'Bulbasaur'}
p=W(W(0x8012AC90)); i=0; print([hex(W(p+4*k)) for k in range(8)])
while i<7 and W(p+4*i)>>24==0x80:
    D=W(p+4*i); o=[F(D+4+4*k)*100 for k in range(3)]; s=W(D+0x1c); print('block',i,[round(x) for x in o]); 
    if s>>24==0x80:
        while W(s)!=0xffffffff:
            t=[F(s+8+4*k)*100+o[k] for k in range(3)]; I=W(s)
            if I in(79,80,90,91,603,1020,1021): print('   ',N.get(I,I),'behavior',W(s+4),[round(x) for x in t],'path',hex(W(s+0x2c)))
            else: print('   .',N.get(I,I),W(s+4),[round(x) for x in t])
            s+=0x30
    i+=1
print('launch choice',[(W(0x802E3048+8*k) if W(0x802E3048+8*k)<200 else hex(W(0x802E3048+8*k)),hex(W(0x802E304C+8*k))) for k in range(3)])
print('water items', [(hex(W(0x802E2908+4*k))) for k in range(6)])
