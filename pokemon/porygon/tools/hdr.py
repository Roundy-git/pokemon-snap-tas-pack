import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *
for a in (0xc8e0,0x1e700): print(sv[a:a+8].hex(),struct.unpack('>f',sv[a+4:a+8]))
