import sys; sys.path[:0]=['/srv/sim/s','/srv/bz/score']
from lib import *
b=open('icy_ph.bin','rb').read()[:0x3a0]
print(view_of(b)); [print(m) for m in mons_of(b)]
