import sys,time; sys.path[:0]=['/srv/bz','/tmp/w/emu']
from bzemu import *; from oracle import prun
mv,stop,sh=sys.argv[1],int(sys.argv[2]),[int(x) for x in sys.argv[3].split(',')]
b=Bz(230,movie=mv,nomovie=False,passive=True,every=True); r=None
try:
    while True:
        f=b.wait()
        if f in sh: b.shot(f'/srv/bz/w/z{f:05d}.png')
        if f==2075: r=b.rd(0x800B0598,0x3a0)
        if f>=stop: break
        b.go(0)
except EOFError: print('eof',f)
b.close(); s=prun([r])[0]; print(f,s['score'],s['same'],s['clr'][:3],s['tot'][:3])
