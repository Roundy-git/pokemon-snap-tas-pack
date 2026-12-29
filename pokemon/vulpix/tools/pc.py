import sys,struct; from aimz import *
for tag in sys.argv[1:]:
    d=pickle.load(open('ph_%s.p'%tag,'rb')); b=d['b']; f=struct.unpack('>6f',b[8:32]); print(tag,[round(x,2) for x in f])
    if os.path.exists('/tmp/%s.wb'%tag):
        W=W3(); q=open('/tmp/%s.wb'%tag,'rb').read(); C.memmove(C.byref(W),q,C.sizeof(W)); W.nrand=0; z=cpw(W); S=d['plan']['S']
        for k,u in enumerate(S):
            wstep(z,*u)
            if k>=len(S)-5: print(k-len(S)+1,[round(x,2) for x in z.c.eye],[round(x,2) for x in z.c.at],hex(u[0]),u[1:])
        print([struct.unpack('>f',b[i:i+4])[0] for i in range(0x24,0x90,4)][:14],[ (round(v.x,1),round(v.y,1),round(v.z,1),round(v.at,2)) for v in z.v])
