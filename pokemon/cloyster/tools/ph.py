import struct,sys
from PIL import Image
sys.path.insert(0,'/tmp/w/emu')
def show(b):
    print('eye',struct.unpack('>3f',b[8:20]),'at',struct.unpack('>3f',b[20:32]))
    for i in range(12):
        w,=struct.unpack('>I',b[32+24*i:36+24*i]); v=struct.unpack('>5f',b[36+24*i:56+24*i])
        if w>>19: print(i,w>>19,hex(w),[round(x,2) for x in v])
if __name__=='__main__':
    import oracle
    P=[open(f,'rb').read() for f in sys.argv[1:]]
    for b in P: show(b)
    for r in oracle.prun(P): print(r)
