import sys; sys.path[:0]=['/tmp/w/emu','/tmp/m']; import oracle,struct,pickle,math
P=pickle.load(open('/tmp/m/evt.ph','rb')); K=sorted(P)
def sw(p):   # Muks 1 and 2 turned back into Grimers, Grimer 3 turned to the camera
    p=bytearray(p); e=struct.unpack('>6f',p[8:32])
    for i in range(12):
        w=struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]
        if w>>19==89: p[0x20+24*i:0x24+24*i]=struct.pack('>I',88<<19)
        elif w>>19==88: x,y,z=struct.unpack('>3f',p[0x28+24*i:0x34+24*i]); p[0x34+24*i:0x38+24*i]=struct.pack('>f',math.atan2(e[0]-e[3],e[2]-e[5]))
    return bytes(p)
R=oracle.prun([P[k] for k in K]); Q=oracle.prun([sw(P[k]) for k in K])
for k,r,q in zip(K,R,Q):
    g=[struct.unpack('>I5f',P[k][0x20+24*i:0x38+24*i]) for i in range(12)]; m=[(v[0]>>19,(v[0]>>13)&63,v[0]&0x1fff,round(v[1],1)) for v in g if v[0]>>19 in(88,89)]
    print(k,m,'as taken',r['score'],r['clr'][:4],r['tot'][:4],'| all Grimer',q['score'],q['same'])
