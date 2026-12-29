import sys,os,math,numpy as np; sys.path.insert(0,'/srv/sim/s'); sys.path.insert(0,'/tmp')
import cart; from cart import *; import lib; from lib import *; from search import *
co=course('valley')
class Gr(C.Structure): _fields_=[('h',C.c_float),('n',C.c_float*3),('t',C.c_int)]
def gh(x,z,b=0): g=Gr(); cart.L.ground(co.c,b,C.c_float(x),C.c_float(z),C.byref(g)); return g.h
def gt(x,z,b=0): g=Gr(); cart.L.ground(co.c,b,C.c_float(x),C.c_float(z),C.byref(g)); return g.t,g.h
SH=[(684.5,1529.9),(1934.2,865.9),(2661.3,601.7)]; SY=[-2.948,-2.948,-3.022]
