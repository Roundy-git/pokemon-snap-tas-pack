import struct
R=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
def off(a): return a-0x802C5C20+0x79F1B0
def W(a,n): return struct.unpack('>%dI'%n,R[off(a):off(a)+4*n])
def dump(n,a,k): print(n,[hex(x) for x in W(a,k)])
dump('main defs',0x802D282C,84)
dump('goldeen def',0x802D2984,4);dump('dratini',0x802D2994,4);dump('magikarp',0x802D29A4,4);dump('rand',0x802D29B4,8)
dump('7A3800 rs',0x802D30C0,8);dump('initdata',0x802D3100,13);dump('2FF4',0x802D2FF4,1)
dump('AA790 rs',0x802EC870,8);dump('B7C0 rs',0x802EC9F0,8)
for a in(0x802D3084,0x802D3098,0x802D30AC,0x802EC994,0x802EC9A8,0x802EC9BC): dump('anim',a,5)
print()
dump('9D0 handlers',0x802EC9D0,8);dump('goldeen init',0x802ECA30,13)
an=W(0x802ECA30+12,1)[0];dump('animsetup',an,4)
ids={0x76:'goldeen',0x93:'dratini',0x81:'magikarp'}
for o in range(0x3F0000,0x850000,4):
    i=struct.unpack('>I',R[o:o+4])[0]
    if i in ids:
        v=struct.unpack('>iffffffff',R[o+4:o+40]); 
        if 0<=v[0]<16 and all(0.1<x<10 for x in v[7:9]) and all(abs(x)<1000 for x in v[1:7]): print(hex(o),ids[i],v)
