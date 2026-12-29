import struct
r=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
D=0x802C71FC-0x6496AC
def w(a):return struct.unpack('>I',r[a-D:a-D+4])[0]
def f(a):return struct.unpack('>f',r[a-D:a-D+4])[0]
for t in (0x802C72B0,0x802C7320,0x802C7360,0x802C73A0,0x802C73E0,0x802C741C,0x802C748C,0x802C74EC,0x802C754C,0x802C6D60,0x802C6D90,0x802C6DB0,0x802C7614,0x802C7634,0x802C7674,0x802C7694):
  print(hex(t))
  for i in range(12):
    a=t+16*i; print('   ',w(a),w(a)&0xff,hex(w(a)),hex(w(a+4)),f(a+8),hex(w(a+12)))
    if w(a)==0x3a or w(a)>0x100: break
for t in range(0x802C71FC,0x802C729C,0x14): print(hex(t),[hex(w(t+4*k)) for k in range(5)],f(t))
print('init',[hex(w(0x802C7590+4*k)) for k in range(18)])
