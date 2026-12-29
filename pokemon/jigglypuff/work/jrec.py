# ride Icy's own inputs from i3150 to the photo, compare the record, and log jiggly states
from jg import *
I=icy(); I=I[1:] if len(I)==7076 else I
g=JG('rec',112); g.load('i3150'); t0=time.time(); B=open('/srv/jp/icy.csv.ph','rb').read(0x3a0)
for n in range(3150,6150):
    g.e.step(*I[n])
print(g.T(),time.time()-t0, bytes(g.e.rd(0x800B0598,0x3a0))==B); b=bytes(g.e.rd(0x800B0598,0x3a0)); print(b[:64].hex(),B[:64].hex()); g.e.close()
