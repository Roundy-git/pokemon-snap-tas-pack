from ae import *
sys.path.insert(0,'/srv/bz'); from bot import photo_info
lg,ph=pickle.load(open('/srv/bz/j/en.p','rb')); p=photo_info(ph+bytes(0x3a0*2)); g=sorted(p['g'],key=lambda g:g[2][2]); s=[(q[0],q[1],*q[2],q[3]) for q in g]
a=photoE(p['E'],p['yaw'],p['pit'],s[0],s[1])
sys.path.insert(0,'/tmp/w/emu')
R=prun([a,ph]); 
for r in R: print({k:r[k] if not hasattr(r[k],'__len__') or len(r[k])<40 else '..' for k in r})
import struct as st
for q in (a,ph): print([round(v,4) for v in st.unpack('>6f',q[8:32])]); [print(i,hex(st.unpack('>I',q[0x20+24*i:0x24+24*i])[0]),[round(v,4) for v in st.unpack('>5f',q[0x24+24*i:0x38+24*i])]) for i in range(5)]
print(a[:8].hex(),ph[:8].hex(),a[0x140:0x180].hex(),ph[0x140:0x180].hex())
