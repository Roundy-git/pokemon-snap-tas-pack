import sys; sys.path.insert(0,'/tmp/w')
from sc import *
p=open('/tmp/w/fin_photo.bin','rb').read()[:0x3a0]; s=prun([p])[0]; print(s['score'],s['same'],s['clr'][:3],s['tot'][:3],s['ctr'][:3],[[round(x,2) for x in getpk(p,i)] for i in range(3)])
