import gzip,struct,sys
r=gzip.open('/mnt/project-files/snapsim/courses/valley.ram.gz').read()
ok=lambda a:0x80000000<=a<0x80400000
w=lambda a:struct.unpack('>I',r[a&0x7fffff:][:4])[0]
f=lambda a:struct.unpack('>f',r[a&0x7fffff:][:4])[0]
import re
for m in re.finditer(struct.pack('>I',0x802d2704),r):
    a=0x80000000+m.start(); print('ref',hex(a),[hex(w(a-8+4*i)) for i in range(6)])
a=w(0x80366BAC)
while w(a+8): a=w(a+8)
while a:
    d=w(a+4); sp=w(d+0x1c); wp=[round(100*f(d+4+4*i)) for i in range(3)]; print('BLK',w(a),wp)
    if sp:
        for k in range(60):
            i=w(sp+0x30*k)
            if i in(0,0xffffffff) or i>2000: break
            q=[round(f(sp+0x30*k+8+4*j),2) for j in range(9)]
            print('  ',i,'beh',w(sp+0x30*k+4),q[:3],q[3:6],'path',hex(w(sp+0x30*k+0x2c)))
    a=w(a+12)
