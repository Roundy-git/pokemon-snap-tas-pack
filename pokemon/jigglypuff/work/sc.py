import sys,struct
sys.path.insert(0,'/srv/bz/score')
from score import prun
d=open(sys.argv[1],'rb').read(); P=[d[i:i+0x3a0] for i in range(0,len(d),0x3a0)]
P=[p for p in P if any(p[:0x40]) and p[0x20:0x24]!=b'\xff'*4]
for i,(p,r) in enumerate(zip(P,prun(P))):
    print(i,r['score'],r['same'],[(a,b,c,w) for a,b,c,w in zip(r['px'],r['clr'],r['tot'],r['ctr']) if a], r['pic'])
    print('  hdr',p[:0x20].hex(),struct.unpack('>6f',p[8:32]))
    for k in range(6):
        q=p[0x20+24*k:0x38+24*k]
        if q[:4]!=b'\xff'*4 and any(q): print('   ',q[:4].hex(),struct.unpack('>I',q[:4])[0]>>19,[round(v,3) for v in struct.unpack('>5f',q[4:])])
    open(sys.argv[1]+'.%d.bin'%i,'wb').write(p)
