import struct
r=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
def o(v): return v-0x802C5C20+0x79F1B0
def W(v): return struct.unpack('>I',r[o(v):o(v)+4])[0]
def F(v): return struct.unpack('>f',r[o(v):o(v)+4])[0]
def tab(a,b):
    for v in range(a,b,16): print('%08x'%v,' '.join('%08x'%W(v+i) for i in range(0,16,4)),' '.join('%.4g'%F(v+i) for i in range(0,16,4)))
if __name__=='__main__':
    print('defs');tab(0x802D282C,0x802D2A00)
    print('A');tab(0x802D3958,0x802D3A80)
    print('B');tab(0x802D3A80,0x802D3C30)
    print('C');tab(0x802EC980,0x802ECA60)
