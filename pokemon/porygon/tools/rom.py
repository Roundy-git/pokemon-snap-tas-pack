import struct,re
R=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
D=0x802E4AA8-0x6CC888
def u(a,n=1): return struct.unpack('>%dI'%n,R[a-D:a-D+4*n])
def f(a,n=1): return struct.unpack('>%df'%n,R[a-D:a-D+4*n])
if __name__=='__main__':
    print('init',[hex(x) for x in u(0x802E4AA8,14)])
    for a in(0x802E46D0,0x802E46E4,0x802E46F8,0x802E470C,0x802E4720,0x802E4734,0x802E4748,0x802E475C,0x802E4770,0x802E4784): print(hex(a),f(a)[0],[hex(x) for x in u(a+4,4)])
    a=0x802E4838
    for t in(0x802E4838,0x802E48B8,0x802E4908,0x802E4938,0x802E49A0,0x802E49E0,0x802E4A10,0x802E4A40):
        print('graph',hex(t))
        for i in range(9):
            w=u(t+16*i,4); print('  ',w[0],hex(w[1]),f(t+16*i+8)[0],hex(w[3]))
            if w[0]==58 : break
    print('rand',[ (hex(x)) for x in u(0x802E4978,10)])
    print('forb',f(0x802E4A60,6),[hex(x) for x in u(0x802E4A60,8)])
