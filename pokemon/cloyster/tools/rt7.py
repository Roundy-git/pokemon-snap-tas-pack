from rt2 import *
k12,k23=int(sys.argv[1]),int(sys.argv[2])
for f in sys.argv[3].split(','):
    N,J,r,O=pickle.load(open('shots/%s.p'%f,'rb')); b=r['b']
    if struct.unpack('>I',b[0x38:0x3c])[0]>>19!=91 or any(struct.unpack('>I',b[32+24*i:36+24*i])[0]>>19==25 for i in range(4)):
        s=[b[32+24*i:56+24*i] for i in range(4)]; s=[x for x in s if struct.unpack('>I',x[:4])[0]>>19==91]; b=b[:32]+b''.join(s)+struct.pack('>I5f',0xfff80000,0,0,0,0,0)+b[0x80:]
    k=r['k3']-1; ks=(k+k23+k12,k+k23,k); print(f,k,fmt(search(b,ks,list(range(38,52)),[0],list(range(0,16)),n=230,rounds=4,w=.012,c=(1.445,.443,50,0,6)),2),flush=True)
