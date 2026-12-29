import struct
rom=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
V=0x802C40A0;R=0x55C110
def o(a): return a-V+R
def w(a): return struct.unpack('>I',rom[o(a):o(a)+4])[0]
def f(a): return struct.unpack('>f',rom[o(a):o(a)+4])[0]
if __name__=='__main__':
    for a in range(0x802CCE80,0x802CD270,4): print(hex(a),'%08x'%w(a),round(f(a),4), end='\n')
