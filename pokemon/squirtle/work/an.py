import gzip,struct,re
R=gzip.open('/srv/sim/s/courses/valley.ram.gz').read(); w=lambda a:struct.unpack('>I',R[a&0x7fffff:(a&0x7fffff)+4])[0]; f=lambda a:struct.unpack('>f',R[a&0x7fffff:(a&0x7fffff)+4])[0]
pb=list(map(int,re.search(r'PoseBonuses\[164\]=\{([^}]*)',open('/srv/sim/s/scoretab.h').read())[1].split(',')))
nm={w(0x802D3450+20*i+8):('idle hop9464 hop9478 walk run applehit fall lie getup turn eat slide swim emerge'.split()[i],f(0x802D3450+20*i+4)) for i in range(14)}
for i in range(67):
    a=0x800AD4B8+12*i
    if w(a)>>16==7 or w(a)==7:
        t=w(a+4); print(hex(w(a)),hex(t),w(a+8))
        for j in range(20):
            for st in (8,): 
                x=[hex(w(t+st*j)),hex(w(t+st*j+4))]; v=f(t+st*j); print(j,v,x,nm.get(w(t+st*j+4)),pb[int(v)] if 0<v<164 else '')
