import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *
g=G('c2',60)
for n in sys.argv[1:]:
    g.load(n); z=g.z; print(n,'rx',z.rx,'ry',z.ry,'ax',z.ax,'ay',z.ay,'sx',z.sx,z.sy,'yaw',z.yaw,z.pitch,'di',z.di,z.turn,'yaw',z.vibon)
    m=g.e.w
    # crosshair ints
g.e.close()
