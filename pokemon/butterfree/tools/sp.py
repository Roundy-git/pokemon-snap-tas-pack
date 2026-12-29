import pickle,struct
S=pickle.load(open('/srv/bz/bfw/spawns.p','rb'))
for k,(d,sp,b) in S.items():
    wp=[100*x for x in struct.unpack('>3f',d[4:16])]; yaw,=struct.unpack('>f',d[16:20])
    print('BLOCK',k,wp,'yaw',yaw,'rev',d[20:24].hex())
    if not b: continue
    for i in range(16):
        r=b[i*0x30:i*0x30+0x30]; id,bh=struct.unpack('>Ii',r[:8])
        if len(r)<0x30 or id==0xffffffff or id>2000 or id==0: break
        v=struct.unpack('>9f',r[8:0x2c]); print('  ',id,bh,[round(100*x) for x in v[:3]],'yaw %.2f'%v[4],r[0x2c:].hex())
