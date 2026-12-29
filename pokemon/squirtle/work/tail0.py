from ev import *
import sys
b=sys.argv[1]; w=ldb(open('st/%s.wb'%b,'rb').read())
for ag in (27,28,28.5,29,29.5,30,30.5,31,32,33):
    z=cpw(w); n=it(); ok=VL.tofin(co.c,C.byref(z),fl(ag),C.byref(n)); s=shot(z); print(ag,ok,n.value,'di',z.c.di,'m %.4f'%z.c.m,s[:3],sd(s[3]),dsc(z))
