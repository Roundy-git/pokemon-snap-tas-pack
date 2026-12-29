import sys,pickle; sys.path[:0]=['/tmp/w','/tmp/w/emu','/srv/bz/s']
from oracle import *; from sc0 import show
O=pickle.load(open(sys.argv[1],'rb')); P=[(o[0],o[3]) for o in O if o[3]]
for (t,p),z in zip(P,prun([p for _,p in P],n=2)): print(t,z['score'],z['clr'][:3],z['tot'][:3],'ctr',z['pic'][:2],[(w>>19,(w>>13)&63,w&255) for i in range(3) for w in struct.unpack('>I',p[0x20+24*i:0x24+24*i]) if w>>19!=8191],round(struct.unpack('>f',p[0x24:0x28])[0],1))
