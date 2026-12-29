import struct,sys
d=open(sys.argv[1],'rb').read()
for i in range(len(d)//0x3a0):
    p=d[i*0x3a0:(i+1)*0x3a0]
    if any(p): print(i,struct.unpack('>2I',p[:8]),[round(x,1) for x in struct.unpack('>6f',p[8:32])],[(struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19,*[round(q,2) for q in struct.unpack('>5f',p[0x24+24*k:0x38+24*k])]) for k in range(6)])
